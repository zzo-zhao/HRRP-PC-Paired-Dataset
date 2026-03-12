### **Dataset of Simulated Cone, Cylinder, and Cone-Cylinder Composite Targets**

This dataset provides simulated data for three types of Perfect Electrical Conductor (PEC) targets: a cone, a cylinder, and a cone-cylinder composite. The detailed dimensional parameters for each target are illustrated in Figure 7.

#### **Target Geometries**

The dataset includes the following three simulated targets:

*   **(a) Cone:** A cone with a base diameter of 0.5 meters and a height of 0.49 meters.
*   **(b) Cylinder:** A cylinder with a diameter of 0.5 meters and a height of 0.5 meters.
*   **(c) Cone-Cylinder Composite:** A composite target consisting of a cone on top of a cylinder. The cylinder has a diameter of 0.5 meters and a height of 0.25 meters. The cone has a height of 0.24 meters.

All dimensions are in meters. To ensure numerical stability during the simulation, the sharp tips of the cone and the cone-cylinder targets are replaced with small paraboloids, each with a radius of 0.01 meters. The points O₁, O₂, and O₃ denote the origin of each target's local coordinate system.

#### **Dataset Structure**

The dataset is organized into two main folders:

*   `hrrp/`: This directory contains High-Resolution Range Profile (HRRP) data for the targets.
*   `pointclouds/`: This directory contains the corresponding point cloud data for the targets.

All files are indexed and described in the `metadata.csv` file. The filename convention is structured to be easily parsed and linked to the metadata.

#### **Metadata and Usage**

The `metadata.csv` file serves as the primary index for the entire dataset. It contains detailed information about each file. The final column, `split`, is provided to facilitate the division of the data into training, validation, and testing sets. Users can customize this column to create their own data splits and use a script to read this file for data loading and processing.

#### **Citation**

If you find this dataset useful in your research, please cite our paper:

```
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
ABSTRACT = {High-Resolution Range Profile (HRRP)-based space object classification is severely limited by aspect sensitivity. Inspired by the intrinsic complementarity between HRRP and LiDAR point clouds, this work investigates the feasibility and effectiveness of fusing these two modalities to address this limitation. We propose the Point-HRRP-Net framework. This framework employs dual-stream extractors to independently encode HRRP electromagnetic signatures and 3D point cloud geometric topologies. Subsequently, a Bi-Directional Cross-Attention (Bi-CA) mechanism is designed to fuse the two modalities. To enable information interaction, this mechanism utilizes point-to-point attention to correlate radar scattering features with 3D geometric points, thereby constructing a comprehensive target representation. Due to data scarcity, we constructed a paired simulation dataset for evaluation. Experimental results demonstrate that the proposed framework consistently outperforms its constituent single-modality baselines. The model achieves 57.67% accuracy on the 180 split and demonstrates generalization capability to unseen viewpoints. Ablation studies further validate the efficacy of the Bi-CA mechanism and the selected feature extractors. Finally, we assess the potential sim-to-real discrepancies and evaluate deployment feasibility across various hardware platforms.},
DOI = {10.3390/rs18060868}
}
```
