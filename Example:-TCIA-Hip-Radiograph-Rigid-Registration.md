# 2D/3D Rigid Registration of Hip Anatomy to a Standard Radiograph

## Introduction
This example demonstrates how xReg utilities and derived programs may be used to rigidly register a patient's hip anatomy (pelvis and each femur) between a 3D CT scan and a _real_ single 2D radiograph. The 3D CT and 2D radiograph image data will be obtained from The Cancer Imaging Archive (TCIA). This differs from the walkthrough examples which only use simulated 2D data.

Although the primary goal is to provide a concrete example for conducting a 2D/3D registration workflow using _real_ data, it does have some clinical relevance.
2D hip radiographs are often collected with the patient in a standing position and enable diagnostics and analysis of the joint under load-bearing scenarios.
This is in contrast to 3D CT scans which are nearly always performed with the patient lying supine or prone and the hip joint not under any strain.
The 3D models of patient anatomy available from CT are potentially useful for conducting more sophisticated biomechanical analyses of the hip joint during standing.
However, since the relative poses of the femurs with respect to the pelvis change as a patient switches between supine/prone and standing positions, using these 3D models is not trivial.
The 2D/3D registration process depicted as part of this example enables use of these 3D models for biomechanical analysis by finding the poses of the pelvis and femurs while the patient is in a standing position.

TODO: comment on 3D resolution of the TCIA data.

The requirements for running this example are as follows:
  * A working build of the xReg library and a subset of the applications:
    * `xreg-convert-dicom-radiograph`,
    * `xreg-regi2d3d-replay`,
    * `xreg-draw-xray-scene` and
    * `xreg-pao-draw-bones`.
  * A working build of the [[Regi2D3D-IPCAI2020|https://github.com/rg2/Regi2D3D-IPCAI2020]] repository, specifically the `xreg-ipcai-intraop-pelvis-femurs-regi` application,
  * 3D Slicer for labeling anatomy and annotating landmarks (example files are provided),
  * Ability to download data from TCIA.

## Running the Example
TODO