# Paired HRRP and point cloud dataset

**8,688 simulated pairs** · 3 target classes · 2,896 pairs per class

[Read the paper](https://doi.org/10.3390/rs18060868) · [Browse the sample index](metadata.csv) · [Cite this work](#citation)

Each sample pairs a radar high-resolution range profile (HRRP) with a 3D point cloud of the same target. The dataset accompanies **Point-HRRP-Net**, published in *Remote Sensing* 18(6), 868 (2026).

![Cone, cylinder and cone–cylinder at 90 degrees. All three HRRPs peak at range bin 211.](assets/paired-samples.png)

At 90°, all three samples peak at **range bin 211** (zero-based). Compare the upper outlines of the point clouds, especially the flat cylinder and the tapered cone–cylinder.

Each column pairs one point cloud with its HRRP from augmentation index 0. The upper panels show all 256 points, tilted by 12° for display and scaled individually to fit. Brightness encodes depth. Thin lines join nearby points in the projection as a visual aid. The lower plots show bins 144–304 of the 512-bin profiles on a shared linear amplitude scale.

[Recreate the figure](scripts/preview.py) from the repository root with `python scripts/preview.py` (NumPy and Matplotlib).

## Load one pair

Use [metadata.csv](metadata.csv) to match files by sample ID. Each row includes the two filenames, angle (`theta`), augmentation index, class name, numeric label and split.

```python
import csv
from pathlib import Path
import numpy as np

with open("metadata.csv", encoding="utf-8-sig") as f:
    row = next(r for r in csv.DictReader(f) if r["sample_id"] == "cone_90_aug0")

hrrp = np.loadtxt(Path("hrrp") / row["hrrp_filename"], delimiter=",")
points = np.load(Path("pointclouds") / row["pointcloud_filename"], allow_pickle=False)
xyz = points[:, :3]
print(hrrp.shape, points.shape)  # (512,) (256, 4)
```

## Split in metadata.csv

| Target | Label | Train | Validation | Test | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cone (`cone`) | 0 | 1,616 | 640 | 640 | 2,896 |
| Cylinder (`cylinder`) | 1 | 1,616 | 640 | 640 | 2,896 |
| Cone–cylinder (`mix`) | 2 | 1,616 | 640 | 640 | 2,896 |
| **All** | | **4,848** | **1,920** | **1,920** | **8,688** |

For custom splits, edit the `split` column in a copy of the index and keep each pair together.

## Target geometry

The simulations use perfect electrical conductors (PEC). See [Figure 7 in the paper](https://doi.org/10.3390/rs18060868) for the dimensions.

*   **(a) Cone:** A cone with a base diameter of 0.5 meters and a height of 0.49 meters.
*   **(b) Cylinder:** A cylinder with a diameter of 0.5 meters and a height of 0.5 meters.
*   **(c) Cone-Cylinder Composite:** A composite target consisting of a cone on top of a cylinder. The cylinder has a diameter of 0.5 meters and a height of 0.25 meters. The cone has a height of 0.24 meters.

All dimensions are in meters. To ensure numerical stability during the simulation, the sharp tips of the cone and the cone-cylinder targets are replaced with small paraboloids, each with a radius of 0.01 meters. The points O₁, O₂, and O₃ denote the origin of each target's local coordinate system.

## Citation

Zhao, Z., Yang, Z., Zhang, H., Wang, Y., & Meng, K. (2026). [Point-HRRP-Net: A Deep Fusion Framework via Bi-Directional Cross-Attention for Space Object Classification Using HRRP and Point Cloud](https://doi.org/10.3390/rs18060868). *Remote Sensing*, 18(6), 868.

<details>
<summary>BibTeX</summary>

```bibtex
@Article{rs18060868,
AUTHOR = {Zhao, Zhenou and Yang, Zhuoyi and Zhang, Haitao and Wang, Yanwei and Meng, Kuo},
TITLE = {Point-HRRP-Net: A Deep Fusion Framework via Bi-Directional Cross-Attention for Space Object Classification Using HRRP and Point Cloud},
JOURNAL = {Remote Sensing},
VOLUME = {18},
YEAR = {2026},
NUMBER = {6},
ARTICLE-NUMBER = {868},
URL = {https://www.mdpi.com/2072-4292/18/6/868},
ISSN = {2072-4292},
DOI = {10.3390/rs18060868}
}
```

</details>
