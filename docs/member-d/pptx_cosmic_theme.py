#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pptx_cosmic_theme.py — Cosmic Indigo & Neon Glassmorphism OpenXML Slide Engine.

Thiết kế lấy cảm hứng trực tiếp từ mẫu Cosmic Tech Presentation người dùng cung cấp:
  - Nền vũ trụ Gradient sâu (#060926 -> #131A5E -> #2E1168) kèm tinh vân, hạt sao, vòng quỹ đạo & khối 3D góc.
  - Khung kính mờ (Frosted Glassmorphism: gradFill alpha 45-58% + viền Neon Cyan/Violet + bóng phát sáng).
  - Chữ tiêu đề lớn phát sáng (Display Bold + Outer Glow), nội dung súc tích tô màu từ khóa (Rich Text Runs).
  - Hỗ trợ KPI khổng lồ (kiểu Slide RESULT 82%/76%), Sơ đồ khối Vector, Mũi tên, Bảng ma trận kính mờ & Khung ảnh.
  - Tuân thủ nghiêm ngặt thứ tự thẻ ECMA-376 OpenXML để mở mượt 100% trên PowerPoint & Google Slides.
"""

from __future__ import annotations

import struct
from pathlib import Path
from typing import Iterable
from xml.sax.saxutils import escape

SLIDE_W = 12_192_000  # 13.333 in (16:9 Widescreen)
SLIDE_H = 6_858_000   # 7.500 in

# Bảng màu chuẩn Cosmic Neon Tech
C_BG_DEEP = "060824"
C_BG_MID = "111856"
C_BG_VIOLET = "2D1268"
C_GLASS_TOP = "212B7E"
C_GLASS_BOT = "111649"
C_CYAN = "38BDF8"
C_ICE = "7DD3FC"
C_MINT = "34D399"
C_PURPLE = "A855F7"
C_LAVENDER = "C4B5FD"
C_AMBER = "FBBF24"
C_CORAL = "FB7185"
C_WHITE = "FFFFFF"
C_TEXT = "F1F5F9"
C_MUTED = "94A3B8"


def emu(inch: float) -> int:
    return int(round(inch * 914_400))


def png_dimensions(path: Path) -> tuple[int, int]:
    raw = path.read_bytes()
    if raw[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", raw[16:24])
    # JPEG fallback if image generator saves JPEG bytes
    if raw[:2] == b"\xff\xd8":
        idx = 2
        while idx < len(raw) - 9:
            if raw[idx] != 0xFF:
                idx += 1
                continue
            marker = raw[idx + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", raw[idx + 5:idx + 9])
                return w, h
            seg_len = struct.unpack(">H", raw[idx + 2:idx + 4])[0]
            idx += 2 + seg_len
    return 1024, 1024


# Một đoạn văn bản định dạng: (text, font_pt, hex_color, bold, font_face)
RunSpec = tuple[str, float, str, bool] | tuple[str, float, str, bool, str]
ParaSpec = list[RunSpec]


class CosmicSlide:
    """Trang slide OpenXML với lớp nền vũ trụ, thẻ kính mờ và đồ họa vector."""

    def __init__(self) -> None:
        self.shapes: list[str] = []
        self.images: list[tuple[str, Path]] = []
        self._next_id = 2

    def _nid(self) -> int:
        i = self._next_id
        self._next_id += 1
        return i

    def add_shape(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        geom: str = "rect",
        fill_hex: str | None = None,
        fill_alpha: int = 100,
        grad_stops: list[tuple[int, str, int]] | None = None,
        grad_angle_deg: int = 45,
        line_hex: str | None = None,
        line_pt: float = 1.2,
        line_alpha: int = 100,
        rot_deg: float = 0.0,
        glow_hex: str | None = None,
        adj: int | None = None,
    ) -> None:
        """Thêm hình khối tuân thủ đúng thứ tự thẻ ECMA-376: xfrm -> prstGeom -> fill -> ln -> effectLst."""
        sid = self._nid()
        rot_attr = f' rot="{int(round(rot_deg * 60000))}"' if rot_deg else ""
        av_xml = f'<a:avLst><a:gd name="adj" fmla="val {adj}"/></a:avLst>' if adj is not None else "<a:avLst/>"

        if grad_stops:
            gs_xml = "".join(
                f'<a:gs pos="{pos * 1000}"><a:srgbClr val="{col}"><a:alpha val="{alp * 1000}"/></a:srgbClr></a:gs>'
                for pos, col, alp in grad_stops
            )
            fill_xml = (
                f'<a:gradFill flip="none" rotWithShape="1"><a:gsLst>{gs_xml}</a:gsLst>'
                f'<a:lin ang="{grad_angle_deg * 60000}" scaled="1"/></a:gradFill>'
            )
        elif fill_hex:
            fill_xml = (
                f'<a:solidFill><a:srgbClr val="{fill_hex}">'
                f'<a:alpha val="{fill_alpha * 1000}"/></a:srgbClr></a:solidFill>'
            )
        else:
            fill_xml = "<a:noFill/>"

        if line_hex and line_pt > 0:
            ln_xml = (
                f'<a:ln w="{int(round(line_pt * 12700))}"><a:solidFill>'
                f'<a:srgbClr val="{line_hex}"><a:alpha val="{line_alpha * 1000}"/></a:srgbClr>'
                f"</a:solidFill></a:ln>"
            )
        else:
            ln_xml = "<a:ln><a:noFill/></a:ln>"

        eff_xml = ""
        if glow_hex:
            eff_xml = (
                f'<a:effectLst><a:outerShdw blurRad="152400" dist="0" dir="0" algn="ctr" rotWithShape="0">'
                f'<a:srgbClr val="{glow_hex}"><a:alpha val="42000"/></a:srgbClr>'
                f"</a:outerShdw></a:effectLst>"
            )

        self.shapes.append(f"""
        <p:sp>
          <p:nvSpPr>
            <p:cNvPr id="{sid}" name="Shape {sid}"/>
            <p:cNvSpPr/>
            <p:nvPr/>
          </p:nvSpPr>
          <p:spPr>
            <a:xfrm{rot_attr}><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>
            <a:prstGeom prst="{geom}">{av_xml}</a:prstGeom>
            {fill_xml}
            {ln_xml}
            {eff_xml}
          </p:spPr>
        </p:sp>""")

    def add_rich_box(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        paragraphs: Iterable[ParaSpec],
        align: str = "l",
        valign: str = "t",
        pad_in: float = 0.08,
        line_spc_pct: int = 120,
        spc_after_pt: float = 4.0,
        text_glow_hex: str | None = None,
        fill_hex: str | None = None,
        fill_alpha: int = 100,
        line_hex: str | None = None,
        line_pt: float = 1.0,
        geom: str = "rect",
        adj: int | None = None,
    ) -> None:
        sid = self._nid()
        av_xml = f'<a:avLst><a:gd name="adj" fmla="val {adj}"/></a:avLst>' if adj is not None else "<a:avLst/>"
        fill_xml = (
            f'<a:solidFill><a:srgbClr val="{fill_hex}"><a:alpha val="{fill_alpha * 1000}"/></a:srgbClr></a:solidFill>'
            if fill_hex
            else "<a:noFill/>"
        )
        ln_xml = (
            f'<a:ln w="{int(round(line_pt * 12700))}"><a:solidFill><a:srgbClr val="{line_hex}"/></a:solidFill></a:ln>'
            if line_hex
            else "<a:ln><a:noFill/></a:ln>"
        )

        p_xmls: list[str] = []
        for runs in paragraphs:
            r_xmls: list[str] = []
            for spec in runs:
                if len(spec) == 5:
                    txt, pt, col, bold, face = spec
                else:
                    txt, pt, col, bold = spec
                    face = "Segoe UI"
                b_attr = ' b="1"' if bold else ""
                glow_xml = (
                    f'<a:effectLst><a:outerShdw blurRad="114300" dist="0" dir="0" algn="ctr">'
                    f'<a:srgbClr val="{text_glow_hex}"><a:alpha val="65000"/></a:srgbClr>'
                    f"</a:outerShdw></a:effectLst>"
                    if text_glow_hex and bold
                    else ""
                )
                r_xmls.append(f"""
                <a:r>
                  <a:rPr lang="vi-VN" sz="{int(round(pt * 100))}"{b_attr} dirty="0">
                    <a:solidFill><a:srgbClr val="{col}"/></a:solidFill>
                    {glow_xml}
                    <a:latin typeface="{face}"/>
                    <a:ea typeface="{face}"/>
                    <a:cs typeface="{face}"/>
                  </a:rPr>
                  <a:t>{escape(txt)}</a:t>
                </a:r>""")
            p_xmls.append(f"""
            <a:p>
              <a:pPr algn="{align}">
                <a:lnSpc><a:spcPct val="{line_spc_pct * 1000}"/></a:lnSpc>
                <a:spcAft><a:spcPts val="{int(round(spc_after_pt * 100))}"/></a:spcAft>
              </a:pPr>
              {''.join(r_xmls)}
            </a:p>""")

        pad = emu(pad_in)
        self.shapes.append(f"""
        <p:sp>
          <p:nvSpPr>
            <p:cNvPr id="{sid}" name="TextBox {sid}"/>
            <p:cNvSpPr txBox="1"/>
            <p:nvPr/>
          </p:nvSpPr>
          <p:spPr>
            <a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>
            <a:prstGeom prst="{geom}">{av_xml}</a:prstGeom>
            {fill_xml}
            {ln_xml}
          </p:spPr>
          <p:txBody>
            <a:bodyPr wrap="square" lIns="{pad}" tIns="{pad}" rIns="{pad}" bIns="{pad}" anchor="{valign}"/>
            <a:lstStyle/>
            {''.join(p_xmls)}
          </p:txBody>
        </p:sp>""")

    # ==================== LỚP NỀN VŨ TRỤ & TRANG TRÍ ====================

    def draw_cosmic_backdrop(self, seed: int = 1) -> None:
        # 1. Nền vũ trụ Gradient chéo sâu thẳm (Deep Space Indigo -> Royal Violet)
        self.add_shape(
            0, 0, 13.333, 7.5,
            grad_stops=[(0, C_BG_DEEP, 100), (52, C_BG_MID, 100), (100, C_BG_VIOLET, 100)],
            grad_angle_deg=35,
        )
        # 2. Quầng sáng Tinh vân mờ (Nebula Glow Orbs)
        if seed % 2 == 1:
            self.add_shape(-1.2, -1.0, 5.2, 4.6, geom="ellipse", fill_hex="4338CA", fill_alpha=18)
            self.add_shape(9.2, 4.0, 5.4, 4.4, geom="ellipse", fill_hex="7E22CE", fill_alpha=22)
            self.add_shape(9.8, -0.8, 4.2, 3.6, geom="ellipse", fill_hex="0284C7", fill_alpha=15)
        else:
            self.add_shape(8.8, -1.2, 5.6, 4.8, geom="ellipse", fill_hex="6D28D9", fill_alpha=22)
            self.add_shape(-1.4, 4.1, 5.0, 4.2, geom="ellipse", fill_hex="0369A1", fill_alpha=18)
            self.add_shape(3.8, 1.5, 5.5, 4.5, geom="ellipse", fill_hex="3730A3", fill_alpha=12)

        # 3. Vòng quỹ đạo ánh sáng nghiêng (Cosmic Orbital Rings — đặc trưng của ảnh mẫu)
        self.add_shape(
            -1.6, -0.8, 4.8, 1.5, geom="ellipse",
            line_hex=C_CYAN, line_pt=1.0, line_alpha=28, rot_deg=-18,
        )
        self.add_shape(
            10.1, 5.9, 4.5, 1.35, geom="ellipse",
            line_hex=C_LAVENDER, line_pt=1.0, line_alpha=28, rot_deg=-15,
        )
        # Hạt hành tinh phát sáng trên quỹ đạo
        self.add_shape(2.35, 0.22, 0.11, 0.11, geom="ellipse", fill_hex=C_CYAN, fill_alpha=75, glow_hex=C_CYAN)
        self.add_shape(10.55, 6.28, 0.10, 0.10, geom="ellipse", fill_hex=C_LAVENDER, fill_alpha=75)

        # 4. Khối pha lê đa giác mờ ở góc (3D Crystal Prism Accents)
        self.add_shape(
            12.35, 0.25, 0.72, 0.72, geom="hexagon",
            fill_hex=C_PURPLE, fill_alpha=14, line_hex=C_LAVENDER, line_pt=0.9, line_alpha=35, rot_deg=18,
        )
        self.add_shape(
            0.22, 6.45, 0.58, 0.58, geom="diamond",
            fill_hex=C_CYAN, fill_alpha=14, line_hex=C_CYAN, line_pt=0.9, line_alpha=35, rot_deg=12,
        )

        # 5. Bụi sao lấp lánh (Starlight Constellation)
        stars = [
            (0.8, 0.4, 0.04, 55), (3.4, 0.3, 0.05, 40), (6.8, 0.25, 0.04, 50),
            (11.5, 0.5, 0.05, 65), (12.8, 2.1, 0.04, 45), (0.35, 2.8, 0.05, 50),
            (12.9, 4.8, 0.04, 55), (1.5, 7.05, 0.04, 40), (7.2, 7.15, 0.05, 45),
        ]
        for sx, sy, sr, sa in stars:
            ox = (sx + (seed * 0.37)) % 13.0
            self.add_shape(ox, sy, sr, sr, geom="ellipse", fill_hex=C_WHITE, fill_alpha=sa)

    def draw_header(self, num: int, title: str, subtitle: str, owner: str = "", owner_color: str = C_CYAN) -> None:
        self.draw_cosmic_backdrop(seed=num)
        # Huy hiệu số Slide bên trái (không gắn tên thành viên ở góc phải)
        self.add_rich_box(
            0.48, 0.26, 1.35, 0.36,
            [[(f"SLIDE {num:02d} / 16", 9.5, C_CYAN, True, "Segoe UI")]],
            align="ctr", valign="ctr", pad_in=0.02,
            fill_hex="152266", fill_alpha=80, line_hex=C_CYAN, line_pt=1.0, geom="roundRect", adj=50000,
        )
        # Tiêu đề chính phát sáng kiểu Cosmic Tech căn giữa cân đối trên toàn Slide
        title_sz = 20.5 if len(title) <= 44 else (18.5 if len(title) <= 52 else 17.0)
        self.add_rich_box(
            1.90, 0.16, 9.53, 0.52,
            [[(title.upper(), title_sz, C_WHITE, True, "Segoe UI Black")]],
            align="ctr", valign="ctr", pad_in=0.02, text_glow_hex="3B82F6", spc_after_pt=0,
        )
        self.add_rich_box(
            1.20, 0.68, 10.93, 0.34,
            [[(subtitle, 11.5, C_ICE, False, "Segoe UI")]],
            align="ctr", valign="ctr", pad_in=0.01, spc_after_pt=0,
        )
        # Đường tia sáng phân cách mảnh dưới tiêu đề
        self.add_shape(
            3.6, 1.04, 6.13, 0.025,
            grad_stops=[(0, C_CYAN, 0), (50, C_CYAN, 85), (100, C_PURPLE, 0)],
            grad_angle_deg=0,
        )

    # ==================== THÀNH PHẦN KÍNH MỜ GLASSMORPHISM ====================

    def add_glass_card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        items: list[tuple[str, str]],
        accent: str = C_CYAN,
        badge: str | None = None,
        body_pt: float = 11.5,
        title_pt: float = 13.5,
        spc_after: float = 4.5,
    ) -> None:
        """Thẻ kính mờ cao cấp: mỗi mục trong `items` là `(cụm_từ_khóa_màu, phần_giải_thích_trắng)`."""
        # Tấm kính mờ
        self.add_shape(
            x, y, w, h, geom="roundRect", adj=4500,
            grad_stops=[(0, C_GLASS_TOP, 64), (100, C_GLASS_BOT, 52)],
            grad_angle_deg=90,
            line_hex=accent, line_pt=1.25, line_alpha=78,
            glow_hex=accent,
        )
        # Thanh sáng điểm nhấn trên đỉnh thẻ
        self.add_shape(x + 0.18, y, min(1.6, w - 0.36), 0.045, geom="roundRect", fill_hex=accent, fill_alpha=95)

        tx = x + 0.16
        tw = w - 0.30
        if badge:
            self.add_rich_box(
                x + 0.16, y + 0.12, 0.44, 0.34,
                [[(badge, 10.0, C_BG_DEEP, True, "Segoe UI Black")]],
                align="ctr", valign="ctr", pad_in=0.01,
                fill_hex=accent, fill_alpha=95, geom="roundRect", adj=50000, spc_after_pt=0,
            )
            self.add_rich_box(
                x + 0.66, y + 0.10, w - 0.80, 0.42,
                [[(title, title_pt - 1.0, C_WHITE, True, "Segoe UI")]],
                valign="ctr", pad_in=0.01, spc_after_pt=0,
            )
            body_y = y + 0.54
        else:
            self.add_rich_box(
                tx, y + 0.10, tw, 0.42,
                [[(title, title_pt - 0.8, accent, True, "Segoe UI")]],
                valign="ctr", pad_in=0.02, spc_after_pt=0,
            )
            body_y = y + 0.52

        paras: list[ParaSpec] = []
        for lead, rest in items:
            runs: ParaSpec = [("▸ ", body_pt, accent, True)]
            if lead:
                runs.append((lead + (" " if rest else ""), body_pt, C_WHITE, True))
            if rest:
                runs.append((rest, body_pt, C_TEXT, False))
            paras.append(runs)

        if paras:
            self.add_rich_box(
                tx, body_y, tw, max(0.30, h - (body_y - y) - 0.06),
                paras, pad_in=0.04, line_spc_pct=116, spc_after_pt=spc_after,
            )

    def add_kpi_card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        big_num: str,
        label: str,
        sub: str,
        accent: str = C_CYAN,
    ) -> None:
        """Ô chỉ số lớn nổi bật giống hệt Slide RESULT (82% / 76%) trong ảnh mẫu."""
        self.add_shape(
            x, y, w, h, geom="roundRect", adj=6500,
            grad_stops=[(0, C_GLASS_TOP, 68), (100, C_GLASS_BOT, 54)],
            grad_angle_deg=90,
            line_hex=accent, line_pt=1.35, line_alpha=85,
            glow_hex=accent,
        )
        self.add_rich_box(
            x + 0.12, y + 0.08, w - 0.24, h * 0.48,
            [[(big_num, 28, accent, True, "Segoe UI Black")]],
            align="l", valign="ctr", pad_in=0.03, text_glow_hex=accent, spc_after_pt=0,
        )
        self.add_rich_box(
            x + 0.12, y + h * 0.50, w - 0.24, h * 0.46,
            [
                [(label, 11.5, C_WHITE, True)],
                [(sub, 10.0, C_ICE, False)],
            ],
            align="l", valign="t", pad_in=0.03, line_spc_pct=112, spc_after_pt=1.5,
        )

    def add_step_node(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        step_tag: str,
        title: str,
        sub: str,
        accent: str = C_CYAN,
    ) -> None:
        """Khối nút quy trình / trạng thái vector phát sáng."""
        self.add_shape(
            x, y, w, h, geom="roundRect", adj=8000,
            grad_stops=[(0, "24308A", 78), (100, "141A56", 68)],
            line_hex=accent, line_pt=1.4, line_alpha=90, glow_hex=accent,
        )
        t_sz = 11.2 if w >= 1.65 else 9.8
        s_sz = 9.4 if w >= 1.65 else 8.6
        self.add_rich_box(
            x + 0.05, y + 0.04, w - 0.10, h - 0.08,
            [
                [(step_tag, 8.8, accent, True, "Segoe UI Black")],
                [(title, t_sz, C_WHITE, True)],
                [(sub, s_sz, C_TEXT, False)],
            ],
            align="ctr", valign="ctr", pad_in=0.02, line_spc_pct=108, spc_after_pt=1.0,
        )

    def add_arrow_right(self, x: float, y: float, w: float = 0.34, h: float = 0.24, color: str = C_CYAN) -> None:
        self.add_shape(x, y, w, h, geom="rightArrow", fill_hex=color, fill_alpha=88)

    def add_arrow_down(self, x: float, y: float, w: float = 0.26, h: float = 0.30, color: str = C_CYAN) -> None:
        self.add_shape(x, y, w, h, geom="downArrow", fill_hex=color, fill_alpha=88)

    def add_erd_pk_fk_box(
        self,
        x: float,
        y: float,
        w: float,
        table_name: str,
        keys: list[tuple[str, str]],
        accent: str = C_CYAN,
    ) -> float:
        """Vẽ bảng ERD tinh gọn chỉ chứa tên bảng + các khóa PK/FK sắc nét trên Slide."""
        hdr_h = 0.26
        row_h = 0.185
        total_h = hdr_h + max(1, len(keys)) * row_h + 0.08
        self.add_shape(
            x, y, w, total_h, geom="roundRect", adj=4000,
            fill_hex="0E154A", fill_alpha=92, line_hex=accent, line_pt=1.25, line_alpha=92,
        )
        self.add_shape(x, y, w, hdr_h, geom="roundRect", adj=4000, fill_hex=accent, fill_alpha=32)
        hdr_pt = 8.4 if len(table_name) <= 18 else 6.6
        self.add_rich_box(
            x + 0.03, y + 0.01, w - 0.06, hdr_h - 0.02,
            [[(table_name, hdr_pt, C_WHITE, True, "Consolas")]],
            align="ctr", valign="ctr", pad_in=0.01, spc_after_pt=0,
        )
        paras: list[ParaSpec] = []
        for k_type, k_col in keys:
            badge_col = C_AMBER if "PK" in k_type else (C_MINT if "UK" in k_type else C_CYAN)
            paras.append([
                (f"{k_type:<5} ", 7.8, badge_col, True, "Consolas"),
                (k_col, 8.2, C_WHITE, False, "Consolas"),
            ])
        self.add_rich_box(
            x + 0.04, y + hdr_h + 0.02, w - 0.08, total_h - hdr_h - 0.03,
            paras, align="l", valign="t", pad_in=0.02, line_spc_pct=106, spc_after_pt=0.8,
        )
        return total_h

    def add_erd_wire(
        self,
        pts: list[tuple[float, float]],
        color: str = C_CYAN,
        thickness_in: float = 0.018,
        alpha: int = 78,
    ) -> None:
        """Vẽ đường nối vuông góc giữa các bảng ERD bằng các đoạn thanh mảnh."""
        t = thickness_in
        for i in range(len(pts) - 1):
            x1, y1 = pts[i]
            x2, y2 = pts[i + 1]
            if abs(y1 - y2) <= 1e-4:
                lx = min(x1, x2)
                lw = abs(x2 - x1) + t
                self.add_shape(lx, y1 - t / 2, lw, t, fill_hex=color, fill_alpha=alpha)
            else:
                ly = min(y1, y2)
                lh = abs(y2 - y1) + t
                self.add_shape(x1 - t / 2, ly, t, lh, fill_hex=color, fill_alpha=alpha)
        # Chấm tròn ở đầu đích (phía bảng con nhận FK)
        ex, ey = pts[-1]
        r = 0.055
        self.add_shape(ex - r / 2, ey - r / 2, r, r, geom="ellipse", fill_hex=color, fill_alpha=95)

    def _draw_sequence_diagram(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        header_text: str,
        lifelines: list[tuple[str, float, float, str]],
        bands: list[tuple[str, str, float, float, str]],
        msgs: list[tuple[int, int, float, str, bool, str, float]],
        accent: str = C_CYAN,
    ) -> None:
        """Bộ dựng UML Sequence Diagram khái quát chuẩn Vector trên nền kính Cosmic."""
        self.add_shape(
            x, y, w, h, geom="roundRect", adj=2800,
            grad_stops=[(0, C_GLASS_TOP, 68), (100, C_GLASS_BOT, 58)],
            line_hex=accent, line_pt=1.3, line_alpha=85, glow_hex=accent,
        )
        self.add_rich_box(
            x + 0.12, y + 0.05, w - 0.24, 0.25,
            [[(header_text, 8.5, accent, True)]],
            align="ctr", valign="ctr", pad_in=0.01, spc_after_pt=0,
        )

        hdr_y = y + 0.34
        hdr_h = 0.32
        line_top = hdr_y + hdr_h
        line_bot = y + h - 0.10

        for b_title, b_sub, by, bh, b_col in bands:
            self.add_shape(
                x + 0.08, by, w - 0.16, bh, geom="roundRect", adj=2500,
                fill_hex=b_col, fill_alpha=9, line_hex=b_col, line_pt=0.75, line_alpha=42,
            )
            self.add_rich_box(
                x + 0.12, by + 0.06, 1.08, bh - 0.12,
                [
                    [(b_title, 7.6, b_col, True, "Segoe UI Black")],
                    [(b_sub, 6.5, C_ICE, False, "Segoe UI")],
                ],
                align="ctr", valign="ctr", pad_in=0.02, line_spc_pct=108, spc_after_pt=1.0,
                fill_hex="0D1446", fill_alpha=88, line_hex=b_col, line_pt=0.9, geom="roundRect", adj=8000,
            )

        for name, cx, bw, col in lifelines:
            self.add_shape(cx - 0.008, line_top, 0.016, line_bot - line_top, fill_hex=col, fill_alpha=34)
            self.add_rich_box(
                cx - bw / 2, hdr_y, bw, hdr_h,
                [[(name, 7.5, C_WHITE, True)]],
                align="ctr", valign="ctr", pad_in=0.01, spc_after_pt=0,
                fill_hex="131C5E", fill_alpha=94, line_hex=col, line_pt=1.15, geom="roundRect", adj=12000,
            )

        min_lx = x + 1.24
        max_rx = x + w - 0.10
        for src_i, dst_i, ay, label, is_dashed, col, min_lw in msgs:
            x1 = lifelines[src_i][1]
            x2 = lifelines[dst_i][1]
            go_right = x2 > x1
            sx = min(x1, x2)
            ex = max(x1, x2)
            head_w = 0.095
            shaft_x = sx + (0.01 if go_right else head_w)
            shaft_w = max(0.05, (ex - sx) - head_w - 0.01)

            if is_dashed:
                pos = shaft_x
                seg_w, gap_w = 0.085, 0.055
                while pos < shaft_x + shaft_w - 0.01:
                    dw = min(seg_w, shaft_x + shaft_w - pos)
                    self.add_shape(pos, ay - 0.010, dw, 0.020, fill_hex=col, fill_alpha=90)
                    pos += seg_w + gap_w
            else:
                self.add_shape(shaft_x, ay - 0.011, shaft_w, 0.022, fill_hex=col, fill_alpha=94)

            tip_x = (ex - head_w) if go_right else sx
            self.add_shape(
                tip_x, ay - 0.048, head_w, 0.096, geom="triangle",
                fill_hex=col, fill_alpha=98, rot_deg=90 if go_right else 270,
            )

            lw = max(abs(x2 - x1) - 0.06, min_lw)
            lx = max(min_lx, min((x1 + x2) / 2 - lw / 2, max_rx - lw))
            self.add_rich_box(
                lx, ay - 0.225, lw, 0.20,
                [[(label, 6.9, C_WHITE if col == C_WHITE else C_TEXT, True)]],
                align="ctr", valign="ctr", pad_in=0.01, line_spc_pct=104, spc_after_pt=0,
                fill_hex="0B103B", fill_alpha=82, geom="roundRect", adj=15000,
            )

    def draw_release_sequence(self, x: float, y: float, w: float, h: float) -> None:
        """Sơ đồ tuần tự khái quát Slide 6: 1. Tải lên (DEV) -> 2. Phê duyệt (QA) -> 3. Thu hồi (ADMIN)."""
        lifelines = [
            ("Developer", x + 1.66, 0.88, C_CYAN),
            ("QA / Admin", x + 2.92, 0.98, C_PURPLE),
            ("Firmware API", x + 4.26, 1.10, C_AMBER),
            ("S3 Storage", x + 5.58, 1.00, "60A5FA"),
            ("PostgreSQL", x + 6.80, 0.96, C_MINT),
        ]
        bands = [
            ("1. TẢI LÊN", "Upload · DEV", y + 0.74, 1.88, C_CYAN),
            ("2. PHÊ DUYỆT", "Four-Eyes · QA", y + 2.68, 1.92, C_PURPLE),
            ("3. THU HỒI", "Opt · ADMIN", y + 4.66, 1.16, C_CORAL),
        ]
        msgs = [
            # Phase 1: Upload
            (0, 2, y + 1.08, "1. POST /api/firmware (file .bin + metadata + SHA-256)", False, C_CYAN, 3.85),
            (2, 3, y + 1.53, "2. Check SHA-256 & versionCode → Lưu S3 lấy fileUrl", False, "60A5FA", 3.80),
            (2, 4, y + 1.98, "3. INSERT status = UPLOADED (uploadedBy) + audit_logs", False, C_MINT, 3.85),
            (2, 0, y + 2.43, "4. 201 Created (Chờ QA duyệt | Lỗi: 400 / 409)", True, C_CYAN, 3.55),
            # Phase 2: Four-Eyes Approval
            (1, 2, y + 3.03, "5. [QA] PATCH /api/firmware/{id}/approve", False, C_PURPLE, 3.20),
            (2, 1, y + 3.48, "6. [QA == uploadedBy] 403 FOUR_EYES_VIOLATION + audit", True, C_CORAL, 4.05),
            (2, 4, y + 3.93, "7. [QA ≠ uploadedBy] UPDATE APPROVED (DB CHECK) + audit", False, C_MINT, 4.20),
            (2, 1, y + 4.38, "8. 200 OK (Sẵn sàng cho Campaign sau check Q8)", True, C_MINT, 3.65),
            # Phase 3: Deprecate (Optional)
            (1, 2, y + 5.04, "9. [ADMIN] PATCH /deprecate → API ghi DEPRECATED + audit", False, C_CORAL, 4.25),
            (2, 1, y + 5.54, "10. 200 OK (Khóa không cho chọn ở Campaign mới)", True, C_AMBER, 3.65),
        ]
        self._draw_sequence_diagram(
            x, y, w, h,
            "SEQUENCE: 1. TẢI LÊN (DEVELOPER)  →  2. PHÊ DUYỆT (QA)  →  3. THU HỒI (ADMIN)",
            lifelines, bands, msgs, accent=C_CYAN,
        )

    def draw_campaign_sequence(self, x: float, y: float, w: float, h: float) -> None:
        """Sơ đồ tuần tự 4 giai đoạn trên Slide 7: 1. Bắt đầu -> 2. Các đợt -> 3. Báo danh -> 4. Kết quả."""
        self.add_shape(
            x, y, w, h, geom="roundRect", adj=2800,
            grad_stops=[(0, C_GLASS_TOP, 68), (100, C_GLASS_BOT, 58)],
            line_hex=C_CYAN, line_pt=1.3, line_alpha=85, glow_hex=C_CYAN,
        )
        self.add_rich_box(
            x + 0.12, y + 0.05, w - 0.24, 0.25,
            [[("SEQUENCE: 1. BẮT ĐẦU  →  2. CÁC ĐỢT  →  3. BÁO DANH  →  4. KẾT QUẢ", 8.8, C_CYAN, True)]],
            align="ctr", valign="ctr", pad_in=0.01, spc_after_pt=0,
        )

        lifelines = [
            ("Operator", x + 1.68, 0.88, C_AMBER),
            ("Campaign API", x + 3.00, 1.12, C_CYAN),
            ("DB + Redis", x + 4.38, 1.06, "60A5FA"),
            ("Device + CDN", x + 5.76, 1.12, C_MINT),
            ("Wave Worker", x + 7.08, 1.04, C_PURPLE),
        ]
        hdr_y = y + 0.34
        hdr_h = 0.32
        line_top = hdr_y + hdr_h
        line_bot = y + h - 0.10

        # Vẽ 4 dải giai đoạn ngang từ trên xuống dưới đúng thứ tự yêu cầu
        bands = [
            ("1. BẮT ĐẦU", "Create & Start", y + 0.74, 1.04, C_CYAN),
            ("2. CÁC ĐỢT", "Canary 1→100%", y + 1.84, 1.04, "60A5FA"),
            ("3. BÁO DANH", "Pull 300s ± Jitter", y + 2.94, 1.38, C_AMBER),
            ("4. KẾT QUẢ", "Promote / Pause", y + 4.38, 1.48, C_MINT),
        ]
        for b_title, b_sub, by, bh, b_col in bands:
            self.add_shape(
                x + 0.08, by, w - 0.16, bh, geom="roundRect", adj=2500,
                fill_hex=b_col, fill_alpha=9, line_hex=b_col, line_pt=0.75, line_alpha=42,
            )
            self.add_rich_box(
                x + 0.12, by + 0.06, 1.08, bh - 0.12,
                [
                    [(b_title, 7.6, b_col, True, "Segoe UI Black")],
                    [(b_sub, 6.5, C_ICE, False, "Segoe UI")],
                ],
                align="ctr", valign="ctr", pad_in=0.02, line_spc_pct=108, spc_after_pt=1.0,
                fill_hex="0D1446", fill_alpha=88, line_hex=b_col, line_pt=0.9, geom="roundRect", adj=8000,
            )

        # Vẽ hộp Participant & đường Lifeline dọc
        for name, cx, bw, col in lifelines:
            self.add_shape(cx - 0.008, line_top, 0.016, line_bot - line_top, fill_hex=col, fill_alpha=34)
            self.add_rich_box(
                cx - bw / 2, hdr_y, bw, hdr_h,
                [[(name, 7.5, C_WHITE, True)]],
                align="ctr", valign="ctr", pad_in=0.01, spc_after_pt=0,
                fill_hex="131C5E", fill_alpha=94, line_hex=col, line_pt=1.15, geom="roundRect", adj=12000,
            )

        # Vẽ 10 thông điệp tuần tự có đánh số qua 4 giai đoạn
        msgs = [
            # Phase 1: Bắt đầu
            (0, 1, y + 1.11, "1. POST /campaigns → API lưu DRAFT + 4 campaign_waves", False, C_CYAN, 3.70),
            (0, 1, y + 1.57, "2. PATCH /start → API giữ Lock(groupId) & lọc máy", False, C_CYAN, 3.60),
            # Phase 2: Các đợt
            (1, 2, y + 2.21, "3. Pre-seed device_tasks 4 đợt (PENDING) · Sem=500", False, "60A5FA", 3.65),
            (1, 0, y + 2.67, "4. Mở Wave 1 (1% RUNNING, +24h) → 200 OK", True, "60A5FA", 3.40),
            # Phase 3: Báo danh
            (3, 1, y + 3.29, "5. POST /device-agent/check-in (HMAC)", False, C_AMBER, 3.15),
            (1, 2, y + 3.73, "6. Check Window (#14) & giữ 1 slot tải", False, C_AMBER, 3.15),
            (1, 3, y + 4.17, "7. 200 OK {UPDATE, CDN URL 15'} | NO_TASK", True, C_CYAN, 3.35),
            # Phase 4: Kết quả
            (3, 1, y + 4.74, "8. POST /result → API cập nhật DB & nhả slot Redis", False, C_WHITE, 3.95),
            (4, 2, y + 5.20, "9. [≥95% + Soak] Đóng Wave k → Mở Wave k+1 / COMPLETED", False, C_MINT, 4.35),
            (4, 0, y + 5.66, "10. [FailureRate > Threshold, N≥50] PAUSED + Alert", True, C_CORAL, 4.45),
        ]
        min_lx = x + 1.24
        max_rx = x + w - 0.10
        for src_i, dst_i, ay, label, is_dashed, col, min_lw in msgs:
            x1 = lifelines[src_i][1]
            x2 = lifelines[dst_i][1]
            go_right = x2 > x1
            sx = min(x1, x2)
            ex = max(x1, x2)
            head_w = 0.095
            shaft_x = sx + (0.01 if go_right else head_w)
            shaft_w = max(0.05, (ex - sx) - head_w - 0.01)

            if is_dashed:
                pos = shaft_x
                seg_w, gap_w = 0.085, 0.055
                while pos < shaft_x + shaft_w - 0.01:
                    dw = min(seg_w, shaft_x + shaft_w - pos)
                    self.add_shape(pos, ay - 0.010, dw, 0.020, fill_hex=col, fill_alpha=90)
                    pos += seg_w + gap_w
            else:
                self.add_shape(shaft_x, ay - 0.011, shaft_w, 0.022, fill_hex=col, fill_alpha=94)

            tip_x = (ex - head_w) if go_right else sx
            self.add_shape(
                tip_x, ay - 0.048, head_w, 0.096, geom="triangle",
                fill_hex=col, fill_alpha=98, rot_deg=90 if go_right else 270,
            )

            lw = max(abs(x2 - x1) - 0.06, min_lw)
            lx = max(min_lx, min((x1 + x2) / 2 - lw / 2, max_rx - lw))
            self.add_rich_box(
                lx, ay - 0.225, lw, 0.20,
                [[(label, 6.9, C_WHITE if col == C_WHITE else C_TEXT, True)]],
                align="ctr", valign="ctr", pad_in=0.01, line_spc_pct=104, spc_after_pt=0,
                fill_hex="0B103B", fill_alpha=82, geom="roundRect", adj=15000,
            )

    def add_glass_table(
        self,
        x: float,
        y: float,
        col_widths: list[float],
        row_h: float,
        headers: list[str],
        rows: list[list[tuple[str, str, bool]]],
        header_accent: str = C_CYAN,
        font_pt: float = 10.2,
    ) -> None:
        """Bảng ma trận kính mờ căn lề chuẩn (mỗi ô là `(text, color_hex, is_bold)`)."""
        total_w = sum(col_widths)
        total_h = row_h * (len(rows) + 1)
        # Khung nền bảng
        self.add_shape(
            x, y, total_w, total_h, geom="roundRect", adj=2500,
            grad_stops=[(0, C_GLASS_TOP, 66), (100, C_GLASS_BOT, 56)],
            line_hex=header_accent, line_pt=1.25, line_alpha=80,
        )
        # Hàng tiêu đề
        self.add_shape(x, y, total_w, row_h, geom="rect", fill_hex=header_accent, fill_alpha=28)
        cx = x
        for idx, h_text in enumerate(headers):
            cw = col_widths[idx]
            algn = "l" if idx <= 1 else "ctr"
            self.add_rich_box(
                cx, y, cw, row_h,
                [[(h_text, font_pt + 0.5, C_WHITE, True)]],
                align=algn, valign="ctr", pad_in=0.06, spc_after_pt=0,
            )
            cx += cw

        # Các hàng dữ liệu
        for r_idx, row in enumerate(rows):
            ry = y + row_h * (r_idx + 1)
            if r_idx % 2 == 1:
                self.add_shape(x + 0.02, ry, total_w - 0.04, row_h, fill_hex=C_WHITE, fill_alpha=5)
            self.add_shape(x + 0.05, ry, total_w - 0.10, 0.012, fill_hex=C_CYAN, fill_alpha=22)
            cx = x
            for c_idx, (cell_txt, cell_col, cell_bold) in enumerate(row):
                cw = col_widths[c_idx]
                algn = "l" if c_idx == 0 or len(cell_txt) > 18 else "ctr"
                self.add_rich_box(
                    cx, ry, cw, row_h,
                    [[(cell_txt, font_pt, cell_col, cell_bold)]],
                    align=algn, valign="ctr", pad_in=0.06, line_spc_pct=112, spc_after_pt=0,
                )
                cx += cw

    def add_framed_image(
        self,
        img_path: Path,
        x: float,
        y: float,
        w: float,
        h: float,
        white_mat: bool = False,
        accent: str = C_CYAN,
        caption: str | None = None,
    ) -> None:
        """Nhúng ảnh giữ nguyên tỷ lệ khung hình bên trong khung kính phát sáng."""
        self.add_shape(
            x, y, w, h, geom="roundRect", adj=3500,
            fill_hex="F8FAFC" if white_mat else "0D1342",
            fill_alpha=96 if white_mat else 65,
            line_hex=accent, line_pt=1.5, line_alpha=88, glow_hex=accent,
        )
        cap_h = 0.36 if caption else 0.0
        inner_x, inner_y = x + 0.10, y + 0.10
        inner_w, inner_h = w - 0.20, h - 0.20 - cap_h

        pw, ph = png_dimensions(img_path)
        scale = min(inner_w / pw, inner_h / ph)
        iw, ih = pw * scale, ph * scale
        ix = inner_x + (inner_w - iw) / 2.0
        iy = inner_y + (inner_h - ih) / 2.0

        rid = f"rIdImg{len(self.images) + 1}"
        self.images.append((rid, img_path))
        sid = self._nid()
        self.shapes.append(f"""
        <p:pic>
          <p:nvPicPr>
            <p:cNvPr id="{sid}" name="Picture {sid}"/>
            <p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr>
            <p:nvPr/>
          </p:nvPicPr>
          <p:blipFill>
            <a:blip r:embed="{rid}"/>
            <a:stretch><a:fillRect/></a:stretch>
          </p:blipFill>
          <p:spPr>
            <a:xfrm><a:off x="{emu(ix)}" y="{emu(iy)}"/><a:ext cx="{emu(iw)}" cy="{emu(ih)}"/></a:xfrm>
            <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
          </p:spPr>
        </p:pic>""")

        if caption:
            self.add_rich_box(
                x + 0.12, y + h - cap_h - 0.04, w - 0.24, cap_h,
                [[(caption, 9.5, "1E293B" if white_mat else C_ICE, True)]],
                align="ctr", valign="ctr", pad_in=0.01, spc_after_pt=0,
            )

    def to_xml(self) -> str:
        return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
       xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
       xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:spTree>
      <p:nvGrpSpPr>
        <p:cNvPr id="1" name=""/>
        <p:cNvGrpSpPr/>
        <p:nvPr/>
      </p:nvGrpSpPr>
      <p:grpSpPr>
        <a:xfrm>
          <a:off x="0" y="0"/><a:ext cx="0" cy="0"/>
          <a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/>
        </a:xfrm>
      </p:grpSpPr>
      {''.join(self.shapes)}
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>"""
