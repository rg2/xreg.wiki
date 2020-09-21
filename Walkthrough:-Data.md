# Walkthrough Files
A list of download links for the files created as a result of following the walkthrough is shown below.
The files are listed in an order that approximately follows the walkthrough steps.
Some of these files may differ from the files created independently on your machine due to various factors, such as random sampling used to create the data, changes in the software, and platform differences.
* [lymph.nii.gz](https://github.com/rg2/xreg-wiki-big-files/releases/download/v0/lymph.nii.gz)
  * Created in [[DICOM conversion and resampling|Walkthrough:-DICOM-Conversion]]
  * Used in [[DICOM conversion and resampling|Walkthrough:-DICOM-Conversion]], [[volume cropping|Walkthrough:-Volume-Cropping]]
* [head.nii.gz](https://github.com/rg2/xreg-wiki-big-files/releases/download/v0/head.nii.gz)
  * Created and used in [[DICOM conversion and resampling|Walkthrough:-DICOM-Conversion]]
* [0522c0012_00.nii.gz](https://github.com/rg2/xreg-wiki-big-files/releases/download/v0/0522c0012_00.nii.gz)
  * Created in [[DICOM conversion and resampling|Walkthrough:-DICOM-Conversion]]
* [ABD_LYMPH_001_00.nii.gz](https://github.com/rg2/xreg-wiki-big-files/releases/download/v0/ABD_LYMPH_001_00.nii.gz)
  * Created in [[DICOM conversion and resampling|Walkthrough:-DICOM-Conversion]]
* [Pelvic-Ref-007_00.nii.gz](https://github.com/rg2/xreg-wiki-big-files/releases/download/v0/Pelvic-Ref-007_00.nii.gz)
  * Created in [[DICOM conversion and resampling|Walkthrough:-DICOM-Conversion]]
  * Used in [[DICOM conversion and resampling|Walkthrough:-DICOM-Conversion]], [[simulated fluoroscopy| Walkthrough:-Simulated-Fluoroscopy]]
* [R.acsv](walkthrough/volume_cropping/R.acsv): Region of interest (ROI) file for the pelvis in `lymph.nii.gz`
  * Created and used in [[volume cropping|Walkthrough:-Volume-Cropping]]
* [pelvis.nii.gz](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/volume_cropping/pelvis.nii.gz): Cropped version of `lymph.nii.gz` about the pelvis using [R.acsv](walkthrough/volume_cropping/R.acsv).
  * Created in [[volume cropping|Walkthrough:-Volume-Cropping]]
  * Used in [[bone segmentation|Walkthrough:-Bone-Segmentation]], [[mesh creation|Walkthrough:-Mesh-Creation]], [[PAO planning and fragment creation|Walkthrough:-PAO-Planning]], [[PAO volumetric modeling|Walkthrough:-Volumetric-Modeling-of-PAO-Adjustments]], [[point cloud to surface registration|Walkthrough:-Point-Cloud-to-Surface-Registration]], [[single-view pelvis registration|Walkthrough:-Single-View-Pelvis-Registration]], [[multi-view/multi-object registration|Walkthrough:-Multiple-View-PAO-Fragment-Registration]]
* [pelvis_seg.nii.gz](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/bone_segmentation/pelvis_seg.nii.gz): Bone segmentation of `pelvis.nii.gz`.
  * Created in [[bone segmentation|Walkthrough:-Bone-Segmentation]]
  * Used in [[mesh creation|Walkthrough:-Mesh-Creation]], [[PAO planning and fragment creation|Walkthrough:-PAO-Planning]], [[screw and K-wire volumetric modeling|Walkthrough:-Volumetric-Modeling-of-Screws-and-Wires-for-PAO]], [[single-view pelvis registration|Walkthrough:-Single-View-Pelvis-Registration]], [[multi-view/multi-object registration|Walkthrough:-Multiple-View-PAO-Fragment-Registration]]
* [pelvis_thresh_sur.ply](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/mesh_creation/pelvis_thresh_sur.ply): Surface mesh created from basic HU thresholding
  * Created in [[mesh creation|Walkthrough:-Mesh-Creation]]
* [pelvis_sur.ply](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/mesh_creation/pelvis_sur.ply): Surface mesh of the pelvis created using `pelvis_seg.nii.gz `
  * Created in [[mesh creation|Walkthrough:-Mesh-Creation]]
  * Used in [[point cloud to surface registration|Walkthrough:-Point-Cloud-to-Surface-Registration]], [[single-view pelvis registration|Walkthrough:-Single-View-Pelvis-Registration]]
* [pelvis_app_lands.fcsv](walkthrough/pao_planning/pelvis_app_lands.fcsv): Landmarks used to define the anterior pelvic plane (APP) of the pelvis in `lymph.nii.gz`, `pelvis.nii.gz`, `pelvis_seg.nii.gz`
  * Created in [[PAO planning and fragment creation|Walkthrough:-PAO-Planning]]
  * Used in [[PAO planning and fragment creation|Walkthrough:-PAO-Planning]], [[PAO random adjustment|Walkthrough:-Simulated-PAO-Adjustments]], [[PAO volumetric modeling|Walkthrough:-Volumetric-Modeling-of-PAO-Adjustments]], [[screw and K-wire volumetric modeling|Walkthrough:-Volumetric-Modeling-of-Screws-and-Wires-for-PAO]], [[simulated fluoroscopy| Walkthrough:-Simulated-Fluoroscopy]], [[multi-view/multi-object registration|Walkthrough:-Multiple-View-PAO-Fragment-Registration]]
* [pao_cut_lands.fcsv](walkthrough/pao_planning/pao_cut_lands.fcsv): Landmarks used to define bilateral PAO plans for the pelvis in `lymph.nii.gz`, `pelvis.nii.gz`, `pelvis_seg.nii.gz`
  * Created and used in [[PAO planning and fragment creation|Walkthrough:-PAO-Planning]]
* [pao_cut_defs.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/pao_planning/pao_cut_defs.h5)
  * Created and used in [[PAO planning and fragment creation|Walkthrough:-PAO-Planning]]
* [pao_cuts_seg.nii.gz](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/pao_planning/pao_cuts_seg.nii.gz)
  * Created in [[PAO planning and fragment creation|Walkthrough:-PAO-Planning]]
  * Used in [[PAO planning and fragment creation|Walkthrough:-PAO-Planning]], [[PAO random adjustment|Walkthrough:-Simulated-PAO-Adjustments]], [[PAO volumetric modeling|Walkthrough:-Volumetric-Modeling-of-PAO-Adjustments]], [[screw and K-wire volumetric modeling|Walkthrough:-Volumetric-Modeling-of-Screws-and-Wires-for-PAO]], [[multi-view/multi-object registration|Walkthrough:-Multiple-View-PAO-Fragment-Registration]]
* [pao_cut_defs_batch_000.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/pao_planning/pao_cut_defs_batch_000.h5)
  * Created and used in [[PAO planning and fragment creation|Walkthrough:-PAO-Planning]]
* [pao_cuts_seg_batch_000.nii.gz](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/pao_planning/pao_cuts_seg_batch_000.nii.gz)
  * Created and used in [[PAO planning and fragment creation|Walkthrough:-PAO-Planning]]
* [test_pao_frag_0.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/simulated_pao_adjustments/test_pao_frag_0.h5)
  * Created in [[PAO random adjustment|Walkthrough:-Simulated-PAO-Adjustments]]
  * Used in [[PAO random adjustment|Walkthrough:-Simulated-PAO-Adjustments]], [[PAO volumetric modeling|Walkthrough:-Volumetric-Modeling-of-PAO-Adjustments]], [[screw and K-wire volumetric modeling|Walkthrough:-Volumetric-Modeling-of-Screws-and-Wires-for-PAO]]
* [test_pao_femur_0.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/simulated_pao_adjustments/test_pao_femur_0.h5)
  * Created in [[PAO random adjustment|Walkthrough:-Simulated-PAO-Adjustments]]
  * Used in [[PAO random adjustment|Walkthrough:-Simulated-PAO-Adjustments]], [[PAO volumetric modeling|Walkthrough:-Volumetric-Modeling-of-PAO-Adjustments]], [[screw and K-wire volumetric modeling|Walkthrough:-Volumetric-Modeling-of-Screws-and-Wires-for-PAO]]
* [pao_vol.nii.gz](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/volumetric_modeling_pao_adjustments/pao_vol.nii.gz)
  * Created in [[PAO volumetric modeling|Walkthrough:-Volumetric-Modeling-of-PAO-Adjustments]]
  * Used in [[screw and K-wire volumetric modeling|Walkthrough:-Volumetric-Modeling-of-Screws-and-Wires-for-PAO]]
* [pelvis_left_insertion_labels.nii.gz](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/volumetric_modeling_screws_kwire/pelvis_left_insertion_labels.nii.gz)
  * Created and used in in [[screw and K-wire volumetric modeling|Walkthrough:-Volumetric-Modeling-of-Screws-and-Wires-for-PAO]]
* [pao_vol_with_kwire.nii.gz](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/volumetric_modeling_screws_kwire/pao_vol_with_kwire.nii.gz)
  * Created in [[screw and K-wire volumetric modeling|Walkthrough:-Volumetric-Modeling-of-Screws-and-Wires-for-PAO]]
  * Used in [[simulated fluoroscopy| Walkthrough:-Simulated-Fluoroscopy]]
* [pao_vol_with_screws.nii.gz](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/volumetric_modeling_screws_kwire/pao_vol_with_screws.nii.gz)
  * Created in [[screw and K-wire volumetric modeling|Walkthrough:-Volumetric-Modeling-of-Screws-and-Wires-for-PAO]]
* [example1_1_pd_003.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/simulated_fluoroscopy/example1_1_pd_003.h5)
  * Created in [[simulated fluoroscopy| Walkthrough:-Simulated-Fluoroscopy]]
  * Used in [[simulated fluoroscopy| Walkthrough:-Simulated-Fluoroscopy]], [[single-view pelvis registration|Walkthrough:-Single-View-Pelvis-Registration]], [[multi-view/multi-object registration|Walkthrough:-Multiple-View-PAO-Fragment-Registration]]
* [example1_1_pose_003.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/simulated_fluoroscopy/example1_1_pose_003.h5)
  * Created and used in [[simulated fluoroscopy| Walkthrough:-Simulated-Fluoroscopy]]
* [pao_w_kwire_mesh.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/simulated_fluoroscopy/pao_w_kwire_mesh.h5)
  * Created and used  in [[simulated fluoroscopy| Walkthrough:-Simulated-Fluoroscopy]]
* [example1_2_pd_003.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/simulated_fluoroscopy/example1_2_pd_003.h5)
  * Created and used  in [[simulated fluoroscopy| Walkthrough:-Simulated-Fluoroscopy]]
* [example1_2_pose_003.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/simulated_fluoroscopy/example1_2_pose_003.h5)
  * Created and used  in [[simulated fluoroscopy| Walkthrough:-Simulated-Fluoroscopy]]
* [example1_3_pd_000.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/simulated_fluoroscopy/example1_3_pd_000.h5)
  * Created and used  in [[simulated fluoroscopy| Walkthrough:-Simulated-Fluoroscopy]]
* [Pelvic-Ref-007_00_app_lands.fcsv](walkthrough/simulated_fluoroscopy/Pelvic-Ref-007_00_app_lands.fcsv)
  * Created and used  in [[simulated fluoroscopy| Walkthrough:-Simulated-Fluoroscopy]]
* [example2_pd_000.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/simulated_fluoroscopy/example2_pd_000.h5)
  * Created and used  in [[simulated fluoroscopy| Walkthrough:-Simulated-Fluoroscopy]]
* [pelvis_preop_lands.fcsv](walkthrough/point_cloud_to_surface_regi/pelvis_preop_lands.fcsv)
  * Created and used in [[point cloud to surface registration|Walkthrough:-Point-Cloud-to-Surface-Registration]]
* [pelvis_intraop_lands.fcsv](walkthrough/point_cloud_to_surface_regi/pelvis_intraop_lands.fcsv)
  * Created and used in [[point cloud to surface registration|Walkthrough:-Point-Cloud-to-Surface-Registration]]
* [pelvis_intraop_point_cloud.fcsv](walkthrough/point_cloud_to_surface_regi/pelvis_intraop_point_cloud.fcsv)
  * Created and used in [[point cloud to surface registration|Walkthrough:-Point-Cloud-to-Surface-Registration]]
* [pelvis_regi.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/point_cloud_to_surface_regi/pelvis_regi.h5)
  * Created and used in [[point cloud to surface registration|Walkthrough:-Point-Cloud-to-Surface-Registration]]
* [pelvis_intraop_point_cloud_regi.fcsv](walkthrough/point_cloud_to_surface_regi/pelvis_intraop_point_cloud_regi.fcsv)
  * Created and used in [[point cloud to surface registration|Walkthrough:-Point-Cloud-to-Surface-Registration]]
* [pelvis_regi_2d_3d_lands.fcsv](walkthrough/single_view_pelvis_regi/pelvis_regi_2d_3d_lands.fcsv)
  * Created and used in [[single-view pelvis registration|Walkthrough:-Single-View-Pelvis-Registration]]
* [example1_1_pd_003_proj_000.nii.gz](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/single_view_pelvis_regi/example1_1_pd_003_proj_000.nii.gz)
  * Created and used in [[single-view pelvis registration|Walkthrough:-Single-View-Pelvis-Registration]]
* [example1_1_pd_003_proj_0_lands.fcsv](walkthrough/single_view_pelvis_regi/example1_1_pd_003_proj_0_lands.fcsv)
  * Created and used in [[single-view pelvis registration|Walkthrough:-Single-View-Pelvis-Registration]]
* [example1_1_pd_003.h5](https://raw.githubusercontent.com/wiki/rg2/jhmr-v2/walkthrough/single_view_pelvis_regi/example1_1_pd_003.h5) (after inserting landmarks from `example1_1_pd_003_proj_0_lands.fcsv`)
  * Created in [[single-view pelvis registration|Walkthrough:-Single-View-Pelvis-Registration]]
  * Used in [[single-view pelvis registration|Walkthrough:-Single-View-Pelvis-Registration]], [[multi-view/multi-object registration|Walkthrough:-Multiple-View-PAO-Fragment-Registration]]

# References
* All of the non-derived data in the walkthrough was obtained from [The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net):
  * Clark K, Vendt B, Smith K, Freymann J, Kirby J, Koppel P, Moore S, Phillips S, Maffitt D, Pringle M, Tarbox L, Prior F. The Cancer Imaging Archive (TCIA): Maintaining and Operating a Public Information Repository, Journal of Digital Imaging, Volume 26, Number 6, December, 2013, pp 1045-1057. ([link](http://link.springer.com/article/10.1007%2Fs10278-013-9622-7))
* The `lymph.nii.gz` and `ABD_LYMPH_001_00.nii.gz` volumes were created using the TCIA "Lymph Nodes" dataset:
  * Holger, Roth, Lu, Le, Seff, Ari, Cherry, Kevin M, Hoffman, Joanne, Wang, Shijun, … Summers, Ronald M. (2015). A new 2.5 D representation for lymph node detection in CT. The Cancer Imaging Archive. http://doi.org/10.7937/K9/TCIA.2015.AQIIDCNM
  * Roth, Holger R and Lu, Le and Seff, Ari and Cherry, Kevin M and Hoffman, Joanne and Wang, Shijun and Liu, Jiamin and Turkbey, Evrim and Summers, Ronald M. A new 2.5 D representation for lymph node detection using random sets of deep convolutional neural network observations. Medical Image Computing and Computer-Assisted Intervention--MICCAI 2014, p520-527, 2014. ([link](https://arxiv.org/abs/1406.2639))
  * Seff, Ari and Lu, Le and Cherry, Kevin M and Roth, Holger R and Liu, Jiamin and Wang, Shijun and Hoffman, Joanne and Turkbey, Evrim B and Summers, Ronald M. 2D view aggregation for lymph node detection using a shallow hierarchy of linear classifiers. Medical Image Computing and Computer-Assisted Intervention--MICCAI 2014, p544-552, 2014. ([link](https://arxiv.org/abs/1408.3337))
* The `head.nii.gz` and `0522c0012_00.nii.gz` volumes were created using the TCIA "Head-Neck Cetuximab" dataset:
  * Bosch, Walter R., Straube, William L., Matthews, John W., & Purdy, James A. (2015). Data From Head-Neck_Cetuximab. The Cancer Imaging Archive. http://doi.org/10.7937/K9/TCIA.2015.7AKGJUPZ
* The `Pelvic-Ref-007_00.nii.gz` volume was created using the TCIA "Pelvic Reference" dataset:
  * Afua A. Yorke, Gary C. McDonald,  David Solis Jr., Thomas Guerrero. (2019) Pelvic Reference Data. The Cancer Imaging Archive. DOI: [10.7937/TCIA.2019.woskq5oo](https://doi.org/10.7937/TCIA.2019.woskq5oo)
  * Yorke A, McDonald GC, Solis Jr. D, Guerrero T. A Statistically Characterized Reference Data Set for Image Registration of Pelvis Using Combinatorial Rigid Registration Registration Optimization (CORRO).
