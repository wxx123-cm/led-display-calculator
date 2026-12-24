"""LED 显示屏参数计算器。

根据屏体宽高和像素间距，估算分辨率、面积、箱体数量和最大功耗。
只使用 Python 标准库，可直接运行。
"""

from __future__ import annotations

import argparse
import math
from dataclasses import asdict, dataclass


@dataclass
class DisplaySpec:
    width_m: float
    height_m: float
    pitch_mm: float
    area_sqm: float
    resolution_x: int
    resolution_y: int
    total_pixels: int
    aspect_ratio: float
    cabinet_columns: int | None
    cabinet_rows: int | None
    cabinet_count: int | None
    estimated_max_power_w: float | None


def calculate_display(
    width_m: float,
    height_m: float,
    pitch_mm: float,
    cabinet_width_mm: float | None = None,
    cabinet_height_mm: float | None = None,
    power_w_per_sqm: float | None = None,
) -> DisplaySpec:
    """计算 LED 显示屏的基本参数。"""
    if width_m <= 0 or height_m <= 0 or pitch_mm <= 0:
        raise ValueError("宽、高和像素间距必须大于 0")
    if (cabinet_width_mm is None) != (cabinet_height_mm is None):
        raise ValueError("箱体宽和高需要同时提供")
    if cabinet_width_mm is not None and (
        cabinet_width_mm <= 0 or cabinet_height_mm is None or cabinet_height_mm <= 0
    ):
        raise ValueError("箱体宽高必须大于 0")
    if power_w_per_sqm is not None and power_w_per_sqm < 0:
        raise ValueError("每平方米功耗不能为负数")

    resolution_x = round(width_m * 1000 / pitch_mm)
    resolution_y = round(height_m * 1000 / pitch_mm)
    area_sqm = width_m * height_m

    cabinet_columns = cabinet_rows = cabinet_count = None
    if cabinet_width_mm is not None and cabinet_height_mm is not None:
        cabinet_columns = math.ceil(width_m * 1000 / cabinet_width_mm)
        cabinet_rows = math.ceil(height_m * 1000 / cabinet_height_mm)
        cabinet_count = cabinet_columns * cabinet_rows

    estimated_max_power_w = (
        round(area_sqm * power_w_per_sqm, 2)
        if power_w_per_sqm is not None
        else None
    )

    return DisplaySpec(
        width_m=width_m,
        height_m=height_m,
        pitch_mm=pitch_mm,
        area_sqm=round(area_sqm, 3),
        resolution_x=resolution_x,
        resolution_y=resolution_y,
        total_pixels=resolution_x * resolution_y,
        aspect_ratio=round(width_m / height_m, 3),
        cabinet_columns=cabinet_columns,
        cabinet_rows=cabinet_rows,
        cabinet_count=cabinet_count,
        estimated_max_power_w=estimated_max_power_w,
    )


def format_spec(spec: DisplaySpec) -> str:
    lines = [
        f"屏体尺寸：{spec.width_m:g} m × {spec.height_m:g} m",
        f"像素间距：P{spec.pitch_mm:g}",
        f"显示面积：{spec.area_sqm:g} ㎡",
        f"分辨率：{spec.resolution_x} × {spec.resolution_y}",
        f"总像素：{spec.total_pixels:,}",
        f"宽高比：{spec.aspect_ratio:g}",
    ]
    if spec.cabinet_count is not None:
        lines.append(
            f"箱体数量：{spec.cabinet_columns} 列 × {spec.cabinet_rows} 行"
            f" = {spec.cabinet_count} 个"
        )
    if spec.estimated_max_power_w is not None:
        lines.append(f"估算最大功耗：{spec.estimated_max_power_w:g} W")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="LED 显示屏参数计算器")
    parser.add_argument("--width", type=float, required=True, help="屏体宽度（米）")
    parser.add_argument("--height", type=float, required=True, help="屏体高度（米）")
    parser.add_argument("--pitch", type=float, required=True, help="像素间距（毫米）")
    parser.add_argument("--cabinet-width", type=float, help="箱体宽度（毫米）")
    parser.add_argument("--cabinet-height", type=float, help="箱体高度（毫米）")
    parser.add_argument("--power-per-sqm", type=float, help="每平方米最大功耗（瓦）")
    parser.add_argument("--json", action="store_true", help="以 JSON 格式输出")
    args = parser.parse_args()

    spec = calculate_display(
        width_m=args.width,
        height_m=args.height,
        pitch_mm=args.pitch,
        cabinet_width_mm=args.cabinet_width,
        cabinet_height_mm=args.cabinet_height,
        power_w_per_sqm=args.power_per_sqm,
    )
    if args.json:
        import json

        print(json.dumps(asdict(spec), ensure_ascii=False, indent=2))
    else:
        print(format_spec(spec))


if __name__ == "__main__":
    main()
