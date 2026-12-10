# CHARM: the Cortical Hierarchy Atlas of the Rhesus Macaque

The Cortical Hierarchy Atlas of the Rhesus Macaque (CHARM; Jung et al., 2021) parcellates the
macaque cerebral cortex, neocortex and allocortex, at six levels, each a partition of the whole
cortical sheet whose regions combine regions of the next finer level. Level 1 has the four lobes
(frontal, parietal, temporal, occipital); at level 2 each lobe is divided into 3 to 6 large regions
(e.g. motor cortex, superior parietal lobule, medial temporal lobe); levels 3 to 6 divide regions
further, typically into 2 or 3; level 6, the finest, follows the D99 atlas (Reveley et al., 2017).
In this template's images, levels 1 to 6 have 4, 17, 36, 54, 88 and 134 regions (TemplateFlow's
`scale-1` to `scale-6`). Each region has one label for both hemispheres.

## Methods

Jung et al. (2021) started from D99 version 1.2a. They repaired by hand two discontinuous regions
(areas 1-2 and 24a), following the atlas of Saleem and Logothetis (2012), warped the D99 template
nonlinearly to NMT v2 and applied the warp to the atlas. The D99 is an ex vivo brain, whose sulcal
banks touch, so the warped cortical regions were masked with the template's cortical gray matter,
which removed labels from the CSF and split regions spread across both banks of a sulcus; the
largest connected part of each region was kept, and the regions were then dilated with AFNI's
`3dROIMaker` to fill unlabelled voxels of the cortical sheet. These regions are the basis of CHARM.

At level 6, most regions are D99 regions; regions smaller than 13.5 mm³ (four voxels of 1.5 mm) were
combined with neighbours, so that they survive the warp to individual monkeys and the voxels of
fMRI. Broader levels combine adjacent regions, by proximity and similarity of cytoarchitecture,
function, nomenclature and connectivity; each region belongs to one region of every broader level.
Not all regions are contiguous: V3 and V4 join their dorsal and ventral parts. Names follow existing
groupings and, at the finer levels, D99; abbreviations do not start with a digit and use underscores
for spaces.

AFNI's changelog for the release TemplateFlow holds (directory version 21) records "+ Removed
hippocampal CHARM regions due to overlap with SARM" and "+ Modified CHARM boundaries to lower
overlap with SARM"; SARM labels the hippocampal formation. Jung et al. (2021) count 134 regions at
level 6 in their Table 3, as the images have, and 139 in their text, as the table has (below). No
source reports an evaluation of the parcellation.

## Files

- `tpl-NMT31Sym_atlas-CHARM_scale-<N>_res-1_dseg.nii.gz` and `..._res-2_dseg.nii.gz` (N = 1 to 6):
  level N on the full-head 0.25 mm grid and on the 0.5 mm grid, the voxels of AFNI's
  `CHARM_<N>_in_NMT_v2.0_sym_fh.nii.gz` and `CHARM_<N>_in_NMT_v2.0_sym_05mm.nii.gz`, as int16.
- `tpl-NMT31Sym_atlas-CHARM_scale-<N>_dseg.tsv`: AFNI's table of level N (`CHARM_key_<N>.txt`), in
  BIDS columns since TemplateFlow 2.0: `index`, `name` (AFNI's full name, e.g. `subgenual_cortex`),
  `abbreviation` (e.g. `area_25`), and `first_level` and `last_level`, the broadest and finest
  levels at which the region is a label, which `tpl-NMT31Sym_atlas-CHARM_scale-<N>_dseg.json`
  describes. AFNI's hierarchy table (`CHARM_key_table.csv`), which gives the region of each level
  that holds each finest region, is not in TemplateFlow.
- `tpl-NMT31Sym_atlas-CHARM_scale-<N>_label-<region>_boundary.surf.gii` (333 files): one triangle
  mesh per region and level, the boundary of the region in both hemispheres, made by AFNI with
  `IsoSurface`, in millimetres of the template's space (its vertices lie next to voxels of the
  region in the `res-1` image). `<region>` is the region's abbreviation in the table of its level,
  with underscores removed and "/" and "-" written as "+" (e.g. `area12m+o` for `area_12m/o`); the
  four lobes of level 1 are `frontal`, `parietal`, `temporal` and `occipital`. Until TemplateFlow
  2.0 the names of the other meshes also held the region's index (`desc-k<index>`).

The tables of levels 3 to 6 keep 12 rows of 8 hippocampal regions that no image labels and that have
no mesh: 140 (`HC`) at level 3; 141 (`HiF`) and 147 (`preS/paraS`) at level 4; 142 (`CA_fields`),
145 (`DG`), 146 (`Sub/proS`) and 147 at level 5; 143 (`CA1-CA3`), 144 (`CA4`), 145, 146 and 147 at
level 6. AFNI's changelog says that hippocampal regions were removed from CHARM in directory version
21 (above); its tables still list them, and TemplateFlow keeps the tables' rows as AFNI distributes
them. NMT v2.1, which TemplateFlow does not hold, removed such rows ("+ Removed non-existent entries
from the CHARM and SARM tables") and gave the regions of the right hemisphere their own labels
(index plus 500).

AFNI distributes CHARM with each variant of NMT v2
(https://afni.nimh.nih.gov/pub/dist/doc/htmldoc/nonhuman/macaque_tempatl/atlas_charm.html).

## License

CC0 1.0 (`CC0-1.0`), as for the template: TemplateFlow's choice, since AFNI states no license or
terms for CHARM.

## References

- Jung B, Taylor PA, Seidlitz J, Sponheim C, Perkins P, Ungerleider LG, Glen D, Messinger A (2021).
  A comprehensive macaque fMRI pipeline and hierarchical atlas. NeuroImage 235:117997.
  https://doi.org/10.1016/j.neuroimage.2021.117997
- Reveley C, Gruslys A, Ye FQ, Glen D, Samaha J, Russ BE, Saad Z, Seth AK, Leopold DA, Saleem KS
  (2017). Three-Dimensional Digital Template Atlas of the Macaque Brain. Cereb Cortex
  27(9):4463-4477. https://doi.org/10.1093/cercor/bhw248
- Saleem KS, Logothetis NK (2012). A Combined MRI and Histology Atlas of the Rhesus Monkey Brain in
  Stereotaxic Coordinates. Academic Press.
