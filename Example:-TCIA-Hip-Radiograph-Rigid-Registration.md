# 2D/3D Rigid Registration of Hip Anatomy to a Standard Radiograph

## Introduction
This example demonstrates how xReg utilities and derived programs may be used to rigidly register a patient's hip anatomy (pelvis and each femur) between a 3D CT scan and a _real_ single 2D radiograph. The 3D CT and 2D radiograph image data will be obtained from The Cancer Imaging Archive (TCIA). This differs from the walkthrough examples which only use simulated 2D data.

Although the primary goal is to provide a concrete example for conducting a 2D/3D registration workflow using _real_ data, it does have some clinical relevance.
2D hip radiographs are often collected with the patient in a standing position and enable diagnostics and analysis of the joint under load-bearing scenarios.
This is in contrast to 3D CT scans which are nearly always performed with the patient lying supine or prone and the hip joint not under any strain.
The 3D models of patient anatomy available from CT are potentially useful for conducting more sophisticated biomechanical analyses of the hip joint during standing.
However, since the relative poses of the femurs with respect to the pelvis change as a patient switches between supine/prone and standing positions, using these 3D models is not trivial.
The 2D/3D registration process depicted as part of this example enables use of these 3D models for biomechanical analysis by finding the poses of the pelvis and femurs while the patient is in a standing position.

The requirements for running this example are as follows:
  * A working build of the xReg library and a subset of the applications:
    * `xreg-convert-dicom-radiograph`,
    * `xreg-regi2d3d-replay`,
    * `xreg-draw-xray-scene` and
    * `xreg-pao-draw-bones`.
  * A working build of the [[Regi2D3D-IPCAI2020|https://github.com/rg2/Regi2D3D-IPCAI2020]] repository, specifically the `xreg-ipcai-intraop-pelvis-femurs-regi` application,
  * 3D Slicer for labeling anatomy and annotating landmarks (example files are provided),
  * Ability to download data from TCIA (e.g. via `curl`, `wget` or web browser).

## Running the Example
### Downloading the Source Images from TCIA
First, we obtain the 3D CT data using the TCIA REST interface.
This data is from the TCGA-BLCA dataset, subject ID: TCGA-G2-A3VY.

The `curl` command (usually included with most MacOS installations and recent Windows 10 installations) for this is:
```
curl "https://services.cancerimagingarchive.net/services/v4/TCIA/query/getImage?SeriesInstanceUID=1.3.6.1.4.1.14519.5.2.1.1706.4016.124291161306415775701317569638" > TCGA-G2-A3VY_ct.zip
```
The corresponding `wget` command, which is typically used on most Linux installations, is:
```
wget "https://services.cancerimagingarchive.net/services/v4/TCIA/query/getImage?SeriesInstanceUID=1.3.6.1.4.1.14519.5.2.1.1706.4016.124291161306415775701317569638" -O TCGA-G2-A3VY_ct.zip
```

Next, we will download some 2D DICOM radiographs using either `curl` or `wget`:
```
curl "https://services.cancerimagingarchive.net/services/v4/TCIA/query/getImage?SeriesInstanceUID=1.3.6.1.4.1.14519.5.2.1.1706.4016.146872675804132000774592060313" > TCGA-G2-A3VY_radiographs_1.zip

curl "https://services.cancerimagingarchive.net/services/v4/TCIA/query/getImage?SeriesInstanceUID=1.3.6.1.4.1.14519.5.2.1.1706.4016.688008491812049140020706213177" > TCGA-G2-A3VY_radiographs_2.zip
```

```
wget "https://services.cancerimagingarchive.net/services/v4/TCIA/query/getImage?SeriesInstanceUID=1.3.6.1.4.1.14519.5.2.1.1706.4016.146872675804132000774592060313" -O TCGA-G2-A3VY_radiographs_1.zip

wget "https://services.cancerimagingarchive.net/services/v4/TCIA/query/getImage?SeriesInstanceUID=1.3.6.1.4.1.14519.5.2.1.1706.4016.688008491812049140020706213177" -O TCGA-G2-A3VY_radiographs_2.zip
```

### Converting the 3D CT from DICOM to NIFTI
Next, the CT scan directory of DICOM slices will be converted into a .nii.gz (NIFTI) volume file for further processing.
The following commands extract the CT DICOM files:
```
mkdir ct_dcm
cd ct_dcm
unzip ../TCGA-G2-A3VY_ct.zip
cd ..
```

This command will convert the DICOM files into a NITFI volume file:
```
xreg-convert-dicom-vols --one ct_dcm TCGA-G2-A3VY_ct.nii.gz
```
No interpolation is performed and the original uniform slice spacing (5 mm) and in-plane pixel spacings are perserved (0.65 mm x 0.65 mm).
The `--one` flag indicates to the tool that only one series is contained in the input directory and therefore only a single volume file will be saved.

The scan may now be loaded in 3D Slicer and should produce views similar to the following:
![Axial Slice](examples/tcia_hip_radiograph_rigid_2d_3d/ct_convert_axial.png)
![Coronal Slice](examples/tcia_hip_radiograph_rigid_2d_3d/ct_convert_coronal.png)
The bluriness of the coronal slice highlights the poor resolution produced by the 5 mm slice spacing.

### Labeling and Segmenting the 3D CT
The `SegmentBoneFromCT` tool used as part of the walkthrough examples will not work here due to the large slice spacing.
Therefore, we used the "Grow From Seeds" functionality provided by the 3D Slicer Segmentation module along with some manual touch-up to get the following labelings:
![Segmentation Axial Slice](examples/tcia_hip_radiograph_rigid_2d_3d/ct_segment_axial.png)
![Segmentation Coronal Slice](examples/tcia_hip_radiograph_rigid_2d_3d/ct_segment_coronal.png)

Note that the intra-slice labeling is of decent quality, yet the inter-slice spacing leaves much to be desired. Despite this poor quality, we will see that a successful 2D/3D registration is still possible.

The labelmap volume is available [here](https://raw.githubusercontent.com/wiki/rg2/xreg/examples/tcia_hip_radiograph_rigid_2d_3d/TCGA-G2-A3VY_ct-label.nii.gz).

TODO: Anatomical landmarks

### Labeling Anatomical Landmarks in the 2D Radiographs

TODO

### Converting the 2D Radiograph DICOMs to HDF5

TODO

## Limitations
TODO: comment on 3D resolution of the TCIA data (5 mm slice spacing).

## Data References
