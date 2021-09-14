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
    * `xreg-draw-xray-scene`,
    * `xreg-create-mesh` and
    * `xreg-remap-tile-proj-data`.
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
Therefore, we used the "Grow From Seeds" functionality provided by the 3D Slicer Segmentation module along with the level-tracing and some manual touch-up to get the following labelings:
![Segmentation Axial Slice](examples/tcia_hip_radiograph_rigid_2d_3d/ct_segment_axial.png)
![Segmentation Coronal Slice](examples/tcia_hip_radiograph_rigid_2d_3d/ct_segment_coronal.png)

Note that the intra-slice labeling is of decent quality, yet the inter-slice spacing leaves much to be desired.
Despite this poor quality, we will see that a successful 2D/3D registration is still possible.
No attention was given to segmenting the vertebrae well, as we are only concerned with hip registration.

The labelmap volume is available [here](https://raw.githubusercontent.com/wiki/rg2/xreg/examples/tcia_hip_radiograph_rigid_2d_3d/TCGA-G2-A3VY_ct-label.nii.gz).

In order to maintain compatibility with the `xreg-ipcai-intraop-pelvis-femurs-regi` application that will be used later to perform the 2D/3D registrations, the following labels where used:
  1. Left hemipelvis
  2. Right hemiplevis
  3. Non-sacral vertebrae,
  4. Sacrum,
  5. Left femur,
  6. Right femur.

Next, anatomical landmarks are annotated using 3D Slicer.
This is the same set of landmarks described in the [[single-view pelvis|Walkthrough:-Single-View-Pelvis-Registration]] registration walkthrough example.

At the very least, the following landmarks must be annotated:
  * Left and right ASIS (`ASIS-l` and `ASIS-r`),
  * Left and right inferior pubic symphysis (`IPS-l` and `IPS-r`) and
  * Left and right femoral head centers (`FH-l` and `FH-r`).

Besides their use for 2D/3D registration initialization, the ASIS and IPS landmarks will be used to establish the anterior pelvic plane (APP) orientation and the FH landmarks will be used as centers of rotation during the femur registrations.

Examples of these annotations are shown below:
![3D Annotations View 1](examples/tcia_hip_radiograph_rigid_2d_3d/ct_annotations_1.png)
![3D Annotations View 2](examples/tcia_hip_radiograph_rigid_2d_3d/ct_annotations_2.png)
![Femoral Head Annotations](examples/tcia_hip_radiograph_rigid_2d_3d/ct_annotations_3.png)

(_yes, I know the segmentation looks like it's from the early 1990s_)

These annotations are provided in FCSV format [here](examples/tcia_hip_radiograph_rigid_2d_3d/pelvis_3d_lands.fcsv).

### Extracting the Radiograph DICOMs

```
mkdir radiograph_dcm
cd radiograph_dcm
unzip ../TCGA-G2-A3VY_radiographs_1.zip
unzip ../TCGA-G2-A3VY_radiographs_2.zip
cd ..
```

We will be using the following radiographs as part of this example:
  * `1-965581fc3af4502514d3669380c44b7f.dcm`,
  * `2-c73e4bdf6c7d19772d00acd2891965fa.dcm`,
  * `1-bd7b5e6f3b5c9bbdf4ec0b5bf7a1f67b.dcm`.

### Labeling Anatomical Landmarks in the 2D Radiographs

Next, we will annotate some of the anatomical landmarks in three of the radiographs. At least four should be annotated per image.

Example annotations for `1-965581fc3af4502514d3669380c44b7f.dcm`:
![1-9655 Anotations](examples/tcia_hip_radiograph_rigid_2d_3d/1-9655_annotations.png)
The above annotations are available in FCSV format [here](examples/tcia_hip_radiograph_rigid_2d_3d/1-9655.fcsv).
Note that there is limited visibility of the left and right femurs in this view.

Example annotations for `2-c73e4bdf6c7d19772d00acd2891965fa.dcm`:
![2-c73e Anotations](examples/tcia_hip_radiograph_rigid_2d_3d/2-c73e_annotations.png)
The above annotations are available in FCSV format [here](examples/tcia_hip_radiograph_rigid_2d_3d/2-c73e.fcsv).
This view has reasonable visibility of the proximal aspect of the femurs, but no visibility of the femoral shafts.

Example annotations for `1-bd7b5e6f3b5c9bbdf4ec0b5bf7a1f67b.dcm`:
![1-bd7b Anotations](examples/tcia_hip_radiograph_rigid_2d_3d/1-bd7b_annotations.png)
The above annotations are available in FCSV format [here](examples/tcia_hip_radiograph_rigid_2d_3d/1-bd7b.fcsv).
This view has almost no view of the right femur and very limited visibility of the left femur and is mainly included only to demonstrate the ability to register a non-AP view.

### Converting the 2D Radiograph DICOMs to HDF5
Next, each DICOM radiograph is converted into an HDF5 file compatible with xReg using the `xreg-convert-dicom-radiograph` tool. This tool also allows the annotated landmarks, stored as .fcsv files, to be imported into the HDF5 file representation.

The following command converts `1-965581fc3af4502514d3669380c44b7f.dcm`:
```
xreg-convert-dicom-radiograph radiograph_dcm/1-965581fc3af4502514d3669380c44b7f.dcm 1-9655_pd.h5 1-9655.fcsv
```
and the `xreg-remap-tile-proj-data` command is used to verify the data by exporting to a remapped PNG with the landmark annotations indicated:
```
xreg-remap-tile-proj-data -d 0.25 -o 1-9655_pd.h5 1-9655_remap.png
```
The `-d 0.25` argument indicates that the projection should be downsampled 4x in each 2D dimension and the `-o` argument indicates that the landmarks should be overlaid.
The remapped projection is shown below:

![1-9655 Projection Remap](examples/tcia_hip_radiograph_rigid_2d_3d/1-9655_remap.png)

Next, `2-c73e4bdf6c7d19772d00acd2891965fa.dcm` is converted:
```
xreg-convert-dicom-radiograph radiograph_dcm/2-c73e4bdf6c7d19772d00acd2891965fa.dcm 2-c73e_pd.h5 2-c73e.fcsv
```

The projection is remapped to PNG:
```
xreg-remap-tile-proj-data -d 0.25 -o 2-c73e_pd.h5 2-c73e_remap.png
```

The remapped projection is shown below:
![2-c73e Projection Remap](examples/tcia_hip_radiograph_rigid_2d_3d/2-c73e_remap.png)

Finally, `1-bd7b5e6f3b5c9bbdf4ec0b5bf7a1f67b.dcm` is converted into HDF5:
```
xreg-convert-dicom-radiograph radiograph_dcm/1-bd7b5e6f3b5c9bbdf4ec0b5bf7a1f67b.dcm 1-bd7b_pd.h5 1-bd7b.fcsv
```

Instead of remapping to a PNG, the projective scene is drawn:
```
xreg-draw-xray-scene -i -l --bg-color 1 1 1 1-bd7b_pd.h5
```
The `-i` flag indicates that the image should be overlaid on the detector plane.
The `-l` flag indicates that the 2D landmark locations should be indicated with green spheres at their locations on the detector.
`--bg-color 1 1 1` indicates that the visualization background should be white, instead of the default shade of blue.

An example of the scene view is shown below:
![1-bd7b Projection View](examples/tcia_hip_radiograph_rigid_2d_3d/1-bd7b_xray_scene.png)

The converted HDF5 data files are available here:
  * [1-9655_pd.h5](https://raw.githubusercontent.com/wiki/rg2/xreg/examples/tcia_hip_radiograph_rigid_2d_3d/1-9655_pd.h5)
  * [2-c73e_pd.h5](https://raw.githubusercontent.com/wiki/rg2/xreg/examples/tcia_hip_radiograph_rigid_2d_3d/2-c73e_pd.h5)
  * [1-bd7b_pd.h5](https://raw.githubusercontent.com/wiki/rg2/xreg/examples/tcia_hip_radiograph_rigid_2d_3d/1-bd7b_pd.h5)

### Perform Registrations to Each Radiograph

```
xreg-ipcai-intraop-pelvis-femurs-regi --no-log-remap 2 TCGA-G2-A3VY_ct.nii.gz TCGA-G2-A3VY_ct-label.nii.gz pelvis_3d_lands.fcsv 1-9655_pd.h5 - pelvis_regi_1-9655.h5 left_femur_regi_1-9655.h5 right_femur_regi_1-9655.h5 left_femur_rel_1-9655.h5 right_femur_rel_1-9655.h5 regi_debug_1-9655.h5
```

```
xreg-regi2d3d-replay --proj-ds 0.5 --video-fps 10 regi_debug_1-9655.h5
```

![1-9655 Regi. Edges Movie](examples/tcia_hip_radiograph_rigid_2d_3d/1-9655_edges.gif)![2-c73e Regi. DRR Movie](examples/tcia_hip_radiograph_rigid_2d_3d/1-9655_mov.gif)

```
xreg-ipcai-intraop-pelvis-femurs-regi --no-log-remap 2 TCGA-G2-A3VY_ct.nii.gz TCGA-G2-A3VY_ct-label.nii.gz pelvis_3d_lands.fcsv 2-c73e_pd.h5 - pelvis_regi_2-c73e.h5 left_femur_regi_2-c73e.h5 right_femur_regi_2-c73e.h5 left_femur_rel_2-c73e.h5 right_femur_rel_2-c73e.h5 regi_debug_2-c73e.h5
```

```
xreg-regi2d3d-replay --proj-ds 0.5 --video-fps 10 regi_debug_2-c73e.h5
```

![2-c73e Regi. Edges Movie](examples/tcia_hip_radiograph_rigid_2d_3d/2-c73e_edges.gif)![2-c73e Regi. DRR Movie](examples/tcia_hip_radiograph_rigid_2d_3d/2-c73e_mov.gif)

```
xreg-ipcai-intraop-pelvis-femurs-regi --no-log-remap 2 TCGA-G2-A3VY_ct.nii.gz TCGA-G2-A3VY_ct-label.nii.gz pelvis_3d_lands.fcsv 1-bd7b_pd.h5 - pelvis_regi_1-bd7b.h5 left_femur_regi_1-bd7b.h5 right_femur_regi_1-bd7b.h5 left_femur_rel_1-bd7b.h5 right_femur_rel_1-bd7b.h5 regi_debug_1-bd7b.h5
```

```
xreg-regi2d3d-replay --proj-ds 0.5 --video-fps 10 regi_debug_1-bd7b.h5
```

![1-bd7b Regi. Edges Movie](examples/tcia_hip_radiograph_rigid_2d_3d/1-bd7b_edges.gif)![1-bd7b Regi. DRR Movie](examples/tcia_hip_radiograph_rigid_2d_3d/1-bd7b_mov.gif)

```
xreg-create-mesh TCGA-G2-A3VY_ct-label.nii.gz pelvis.ply 1 2
xreg-create-mesh TCGA-G2-A3VY_ct-label.nii.gz left_femur.ply 5
xreg-draw-xray-scene -i 1-bd7b_pd.h5 pelvis.ply pelvis_regi_1-bd7b.h5 left_femur.ply left_femur_regi_1-bd7b.h5  --bg-color 1 1 1 --mesh-color-bone
```

![1-bd7b Regi. Scene View 1](examples/tcia_hip_radiograph_rigid_2d_3d/1-bd7b_regi_scene_1.png)

![1-bd7b Regi. Scene View 2](examples/tcia_hip_radiograph_rigid_2d_3d/1-bd7b_regi_scene_2.png)

## Limitations

* TODO: comment on 3D resolution of the TCIA data (5 mm slice spacing).
* TODO: clinical relevance of the radiograph data - was the patient actually standing?

## Data References
The results shown here are in whole or part based upon data generated by the TCGA Research Network: http://cancergenome.nih.gov/.

* Kirk, S., Lee, Y., Lucchesi, F. R., Aredes, N. D., Gruszauskas, N., Catto, J., … Lemmerman, J. (2016). Radiology Data from The Cancer Genome Atlas Urothelial Bladder Carcinoma [TCGA-BLCA] collection. The Cancer Imaging Archive. http://doi.org/10.7937/K9/TCIA.2016.8LNG8XDR
* Clark K, Vendt B, Smith K, Freymann J, Kirby J, Koppel P, Moore S, Phillips S, Maffitt D, Pringle M, Tarbox L, Prior F. The Cancer Imaging Archive (TCIA): Maintaining and Operating a Public Information Repository, Journal of Digital Imaging, Volume 26, Number 6, December, 2013, pp 1045-1057. ([paper](http://link.springer.com/article/10.1007%2Fs10278-013-9622-7))