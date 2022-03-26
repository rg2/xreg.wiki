# C-arm Orbital Rotation Axis Calculation
This page is currently under construction!

## Introduction
TODO: Provide motivation and describe the overall strategy.

## Running the Example
### Acquiring the Data
Download the sawbones dataset here (link will be published soon).
The `10_sawbones.zip` file contains a CT scan of several sawbones phantom objects and a collection 2D fluoroscopy images of one phantom.
Extract the contents:
```
unzip 10_sawbones.zip
```
This will create a new `sawbones` directory.
The CT scan data is located in `sawbones/ct` and the fluoroscopy data is located in `sawbones/fluoro`.

Although some manual annotation is required in order to fully complete the processing steps of this example, example annotations are also available for use:
  * A region of interest (ROI) used to tightly crop the original CT volume to the appropriate phantom object is available [here](examples/c-arm_orbital_rotation/cut_pelvis_roi.acsv),
  * A labeling labeling of the phantom objection from the cropped CT is available [here](https://raw.githubusercontent.com/wiki/rg2/xreg/examples/c-arm_orbital_rotation/saw_bone_00_FC18_crop-label.nii.gz),
  * 3D landmarks of the phantom object are available [here](examples/c-arm_orbital_rotation/ct_lands.fcsv),
  * 2D landmarks for fluoroscopy frames 39-69 are available [here](https://raw.githubusercontent.com/wiki/rg2/xreg/examples/c-arm_orbital_rotation/sawbones_2d_landmarks.zip) and may be extracted into the working directory:
```
unzip sawbones_2d_landmarks.zip
```
### Convert the DICOM CT Series to 3D NIFTI Files
Conversion of the DICOM CT series is accomplished using the following command:
```
xreg-convert-dicom-vols --name-w-conv ./sawbones/ct .
```
This will retain the native spacing of each DICOM series - no resampling is performed.
The `--name-w-conv` flag will incorporate the convolution kernel used for 3D reconstruction into the output file names. This will allow us to more easily choose the appropriate series.
After the command completes, the following files should exist:
  * `saw_bone_00_FC18.nii.gz`
  * `saw_bone_01_FC30.nii.gz`

`FC18` indicates a soft-tissue reconstruction kernel and `FC30` indicates a bone reconstruction kernel. The soft-tissue reconstruction file, `saw_bone_00_FC18.nii.gz`, will be used in this example.
The reconstruction kernel type may also be inferred by reading the `Series Description` DICOM tag (`0008|103e`) using the `xreg-report-dcm` tool. The series with description text containing "Bone" indicates a bone tissue reconstruction, while the description text with "Body" indicates a soft-tissue reconstruction.

### Cropping to the Phantom Object
When opening up the CT volume in 3D Slicer, it is easily seen that more than one sawbones object is present in the scan.
This is demonstrated in the following coronal slice and volume rendering:
![Uncropped CT Coronal Slice](examples/c-arm_orbital_rotation/uncropped_ct_screenshot_01.png)
![Uncropped CT Volume Rendering](examples/c-arm_orbital_rotation/uncropped_ct_screenshot_02.png)

Manual adjustment of the windowing enhances the contrast between the objects and air:
![Adjusted Window](examples/c-arm_orbital_rotation/uncropped_ct_screenshot_03.png)

The most superior (top) sawbones phantom object will be used in this example. Osteotomies were performed on this object prior to imaging and is the reason for the missing left acetabulum, which is actually located inferior to this object in the scan (most easily seen in the volume rendering above).

Next, annotate a ROI about the sawbones of interest so that it may be cropped into a sub-volume:
![ROI CT Coronal Slice](examples/c-arm_orbital_rotation/ct_roi_01.png)
![ROI CT Axial Slice](examples/c-arm_orbital_rotation/ct_roi_02.png)
![ROI CT Volume Rendering](examples/c-arm_orbital_rotation/ct_roi_03.png)

Save the ROI to `cut_pelvis_roi.acsv`.

A previously created ROI file is also available [here](examples/c-arm_orbital_rotation/cut_pelvis_roi.acsv).
When loading this file, check the `Show Options` checkbox and select the `ROI` radial button.

The full CT volume may be cropped with the following command:
```
xreg-crop-vol saw_bone_00_FC18.nii.gz cut_pelvis_roi.acsv saw_bone_00_FC18_crop.nii.gz
```

The cropped volume may then be visualized in 3D Slicer:
![Cropped CT Coronal Slice](examples/c-arm_orbital_rotation/cropped_ct_screenshot_01.png)
![Cropped CT Axial Slice](examples/c-arm_orbital_rotation/cropped_ct_screenshot_02.png)
![Cropped CT Volume Rendering](examples/c-arm_orbital_rotation/cropped_ct_screenshot_03.png)

The separate acetabulum fragment and the scanner bed are still visible in this cropped volume, which will most likely reduce the quality of the 2D/3D registrations. One possible solution, which is discussed in the following section, would be to segment the object we are concerned with.

### Segmentation
Segmenting the larger sawbones pelvis fragment is possible with some basic operations using the Segmentation module in 3D Slicer.

First, a thresholding is performed, labeling all voxels with intensities greater than -819 HU as foreground:
![Threshold CT Coronal Slice](examples/c-arm_orbital_rotation/ct_segmentation_01.png)

This threshold value was found by manually adjusting the slider and interpreting the segmentation preview.

Next, the "islands" tools are used to interactively click on the acetabulum fragment group of labels and remove it:
![Fragment Remove Islands CT Coronal Slice Before](examples/c-arm_orbital_rotation/ct_segmentation_02.png)
![Fragment Remove Islands CT Coronal Slice After](examples/c-arm_orbital_rotation/ct_segmentation_03.png)

The pelvis object labels are disconnected from the scanner bed labels by first performing an erosion using the "Shrink" option of the "Margin" tools with a size of 2 mm. The first screenshot below is just prior to erosion and the second screenshot is just afterwards:
![CT Axial Slice Before Erosion](examples/c-arm_orbital_rotation/ct_segmentation_04.png)
![CT Axial Slice After Erosion](examples/c-arm_orbital_rotation/ct_segmentation_05.png)

Once again, the "islands" tool is used. This time, only the large pelvis group of labels is kept by using the "Keep Selected Island" tool:
![CT Axial Slice After Selecting Pelvis Island](examples/c-arm_orbital_rotation/ct_segmentation_06.png)

Finally, correct pelvis labels that were removed during the erosion operation are restored using a dilation operation. This is accomplished using the "Grow" option of the "Margin" tools with a size of 2 mm:
![CT Axial Slice After Dilation](examples/c-arm_orbital_rotation/ct_segmentation_07.png)

That completes the labeling process. It is important to emphasize that the labeling does not need to be perfect, but rather "good enough" to enable quality 2D/3D registrations.

This segmentation is exported to a labelmap and saved to disk as `saw_bone_00_FC18_crop-label.nii.gz`.

A previously created labeling is available [here](https://raw.githubusercontent.com/wiki/rg2/xreg/examples/c-arm_orbital_rotation/saw_bone_00_FC18_crop-label.nii.gz).

For futher validation of the segmentation, a 3D mesh may be created and visualized using the following commands:
```
xreg-create-mesh saw_bone_00_FC18_crop-label.nii.gz pelvis_mesh.h5
xreg-show-mesh pelvis_mesh.h5 --mesh-color-bone
```

This should produce a view similar to the following:
![3D View of Segmented Mesh](examples/c-arm_orbital_rotation/ct_segmentation_08.png)

### Landmark Annotations
Corresponding sets of landmarks must be established in the 3D CT coordinate frame and each 2D view in order to initialize each 2D/3D registration. At least 4 corresponding landmarks must be annotated in each view to perform this initialization.
The following anatomical landmarks will be used in this example:
  * Left and right anterior superior iliac spine (ASIS-l, ASIS-r),
  * Right anterior inferior iliac spine (AIIS-r),
  * Right femoral head center (FH-r),
  * Right greater sciatic notch (GSN-r),
  * Inferior tip of sacrum (IS),
  * Left and right inferior obturator foramen (IOF-l, IOF-r),
  * Left and right medial obturator foramen (MOF-l, MOF-r),
  * Left and right superior pubis symphysis (SPS-l SPS-r),
  * Left and right inferior pubis symphysis (IPS-l, IPS-r).

The sawbones object has two metallic screws which connect each hemipelvis to the sacrum. The left and right screw heads (SH-l, SH-r) and screw tips (ST-l, ST-r) are used as landmarks.

Four metallic beads that were inserted into the ilium surface will also be used. Starting from most superior and in clockwise order (when viewing at an AP perspective in front of the patient), they are numbered 1, 2, 3, 4.

The large number of landmarks is necessary in order to have a sufficient number of visible landmarks in each 2D view.

The following images show example 3D annotations overlaid on a 3D mesh created from the segmentation and a volume rendering thresholded to best show the metallic objects:
![CT Landmarks Segmentation](examples/c-arm_orbital_rotation/lands_ct_1.png)
![CT Landmarks Volume Rendering](examples/c-arm_orbital_rotation/lands_ct_2.png)

Save these landmarks as `ct_lands.fcsv`.
A previous set of 3D annotations is available [here](examples/c-arm_orbital_rotation/ct_lands.fcsv).

The 2D landmarks for each fluoroscopy image may be annotated by opening each fluoroscopy DICOM file (located in `sawbones/fluoro/dicom`) in 3D Slicer and picking the visible landmarks.
The desired DICOM files may be loaded into 3D Slicer by either using the "Data" button or by dragging and dropping the files into the 3D Slicer window.
It is **not** necessary to use the separate DICOM module in 3D Slicer.

This example will assume that landmarks are annotated for projections 39-69.
However, users are free to annotate different sets of images and update the appropriate commands as needed.

Each projection's annotations are assumed to be saved in their own FCSV file within a `sawbones_2d_landmarks` subdirectory with filename equal to the DICOM file name with a `.fcsv` suffix. For example, `sawbones_2d_landmarks/39_1.fcsv` would store the landmarks for the projection image: `sawbones/fluoro/39_1`.

Example annotations for projections 40, 42, 43, 57 and 69 are shown in the following images:
![2D Annotations Projection 40](examples/c-arm_orbital_rotation/lands_2D_40.png)
![2D Annotations Projection 42](examples/c-arm_orbital_rotation/lands_2D_42.png)
![2D Annotations Projection 43](examples/c-arm_orbital_rotation/lands_2D_43.png)
![2D Annotations Projection 57](examples/c-arm_orbital_rotation/lands_2D_57.png)
![2D Annotations Projection 69](examples/c-arm_orbital_rotation/lands_2D_69.png)

Previous 2D annotations saved in a single .zip file are available [here](https://raw.githubusercontent.com/wiki/rg2/xreg/examples/c-arm_orbital_rotation/sawbones_2d_landmarks.zip).

### Registrations to 2D Fluoroscopy
TODO: link to Python script with all commands.
