# SARM: the Subcortical Atlas of the Rhesus Macaque

The Subcortical Atlas of the Rhesus Macaque (SARM; Hartig et al., 2021) parcellates the subcortex of
the rhesus macaque at six levels, "from small, fine-grained ROIs to broader composites of multiple
ROIs". Its "parcellation and nomenclature reflect those of the 4th edition of the Rhesus Monkey
Brain in Stereotaxic Coordinates (Paxinos et al., in preparation), rather than proposing yet another
novel atlas"; AFNI's SARM page and Jung et al. (2021) cite that edition with the 2009 one (Paxinos
et al., 2009). Level 1 has five divisions: telencephalon, diencephalon, mesencephalon, metencephalon
and myelencephalon. The tables of levels 1 to 6 (TemplateFlow's `scale-1` to `scale-6`) have 5, 15,
35, 70, 167 and 206 regions. Hartig et al. count "210 primary regions-of-interest (ROIs)"; no source
explains the difference with the 206 regions of level 6. Each region has one label for both
hemispheres. AFNI's changelog calls the version TemplateFlow holds "SARM v1.0".

## Methods

Hartig et al. (2021) parcellated the subcortex on "a high-resolution ex vivo structural imaging
scan" of a macaque, with histological data (AFNI's SARM page), warped the scan and its parcellation
to NMT v2, and refined the parcellation there. AFNI's NMT v2 README adds that the regions were
warped to the symmetric NMT v2, "where they were manually refined to correct for warping
inaccuracies", and that the labels were then combined into composite regions to form the six levels.
The NMT v2 tissue segmentation takes its subcortical gray matter, outside the cerebellum, from SARM
regions (Jung et al., 2021).

## Evaluation

As a test, Hartig et al. (2021) localized the dorsal lateral geniculate nucleus with fMRI in three
macaques (a flickering checkerboard), and found significant activation in that region of the atlas.

## Files

- `tpl-NMT31Sym_atlas-SARM_scale-<N>_res-1_dseg.nii.gz` and `..._res-2_dseg.nii.gz` (N = 1 to 6):
  level N on the full-head 0.25 mm grid and on the 0.5 mm grid, the voxels of AFNI's
  `SARM_<N>_in_NMT_v2.0_sym_fh.nii.gz` and `SARM_<N>_in_NMT_v2.0_sym_05mm.nii.gz`, as int16.
- `tpl-NMT31Sym_atlas-SARM_scale-<N>_dseg.tsv`: AFNI's table of level N (`SARM_key_<N>.txt`), in
  BIDS columns since TemplateFlow 2.0: `index`, `name` (AFNI's full name, e.g. `thalamus`),
  `abbreviation` (e.g. `Thal`), and `first_level` and `last_level`, the broadest and finest levels
  at which the region is a label, which `tpl-NMT31Sym_atlas-SARM_scale-<N>_dseg.json` describes.
  AFNI's hierarchy table (`SARM_key_table.csv`) is not in TemplateFlow.
- `tpl-NMT31Sym_atlas-SARM_scale-<N>_label-<region>_boundary.surf.gii` (498 files): one triangle
  mesh per region and level, the boundary of the region in both hemispheres, made by AFNI with
  `IsoSurface`, in millimetres of the template's space (its vertices lie next to voxels of the
  region in the `res-1` image). `<region>` is the region's abbreviation in the table of its level,
  with underscores removed and "/" and "-" written as "+". Until TemplateFlow 2.0 their names also
  held the region's index (`desc-k<index>`).

The `res-2` images, as AFNI's 0.5 mm files, lack six regions that `res-1` and the meshes have: 81
(`MEm`), 100 to 102 (`Pit`, `APit`, `PPit`, the pituitary), almost all outside the brain mask; 296
(`obex`), 8 voxels of `res-1`; and 317 (`pyx`), which lies wholly below the `res-2` grid (z = -13.5
to -9.75 mm at `res-1`; the lowest voxel centre of `res-2` is at z = -7.875 mm). AFNI does not say
how it made its 0.5 mm files.

NMT v2.1, which TemplateFlow does not hold, added 1000 to the SARM indices "to ensure full
compatibility with CHARM" and gave the regions of the right hemisphere their own labels (plus 500).
AFNI distributes SARM with NMT v2
(https://afni.nimh.nih.gov/pub/dist/doc/htmldoc/nonhuman/macaque_tempatl/atlas_sarm.html).

## License

CC0 1.0 (`CC0-1.0`), as for the template: TemplateFlow's choice, since AFNI's SARM page, the SARM
README and the NMT v2 package state no license or terms for SARM.

## References

- Hartig R, Glen D, Jung B, Logothetis NK, Paxinos G, Garza-Villarreal EA, Messinger A, Evrard HC
  (2021). The Subcortical Atlas of the Rhesus Macaque (SARM) for neuroimaging. NeuroImage
  235:117996. https://doi.org/10.1016/j.neuroimage.2021.117996
- Jung B, Taylor PA, Seidlitz J, Sponheim C, Perkins P, Ungerleider LG, Glen D, Messinger A (2021).
  A comprehensive macaque fMRI pipeline and hierarchical atlas. NeuroImage 235:117997.
  https://doi.org/10.1016/j.neuroimage.2021.117997
- Paxinos G, Huang X-F, Petrides M, Toga AW (2009). The Rhesus Monkey Brain in Stereotaxic
  Coordinates, 2nd ed. San Diego: Elsevier Academic Press.
- Paxinos G, Petrides M, Evrard HC (in preparation). The Rhesus Monkey Brain in Stereotaxic
  Coordinates, 4th ed. Elsevier.
