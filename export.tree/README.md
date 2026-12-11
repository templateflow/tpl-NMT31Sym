# The NIMH Macaque Template v2 (NMT v2), symmetric

The symmetric NIMH Macaque Template, version 2.0 (Jung et al., 2021): an average of in vivo
T1-weighted scans of 31 rhesus macaques (*Macaca mulatta*), in the orientation of the Horsley-Clarke
stereotaxic apparatus (Horsley & Clarke, 1908) and with its origin at ear bar zero, together with a
brain mask, a five-class tissue segmentation, other masks, cortical surfaces and three atlases:
CHARM (cortex), SARM (subcortex) and D99. Jung et al. built it from the scans of the first NMT
(Seidlitz et al., 2018), and the AFNI team at the National Institute of Mental Health (NIMH)
distributes it (https://afni.nimh.nih.gov/NMT) as
https://afni.nimh.nih.gov/pub/dist/atlases/macaque/nmt/NMT_v2.0_sym.tgz, with an asymmetric NMT v2,
a later NMT v2.1 and the earlier NMT v1 series, which TemplateFlow does not hold. NMT31Sym is
TemplateFlow's only macaque template.

AFNI's README of this release, the README of this template until TemplateFlow 2.0, is kept byte for
byte in [docs/NMTv2-README.md](docs/NMTv2-README.md). It gives AFNI's file names and the use of the
template with AFNI. It predates the papers (it cites Jung et al. and Hartig et al. as preprints,
Lepage et al. as submitted), and calls the monkeys "adult", where Seidlitz et al. (2018) write
"juveniles and adults".

## Participants

31 rhesus macaques of the NIMH Central Animal Facility, 25 males and 6 females, the cohort of the
first NMT. They "were juveniles and adults between 3.2 and 13.2 years old when the anatomical scans
were collected (average of 5.5 years)" and weighed 6.5 kg on average (Seidlitz et al., 2018); Lepage
et al. (2021) give 5.2 ± 1.9 years and 6.3 ± 1.7 kg for the same animals. None had undergone an
invasive brain procedure.

Each monkey, under isoflurane in the sphinx position, had T1-weighted MDEFT (modified driven
equilibrium Fourier transform) scans on a 4.7 T Bruker Biospec 47/40 at the NIH MRI Facility, with a
single-loop coil of 14 or 16.5 cm: field of view 96 × 96 × 70 mm, 0.5 mm isotropic voxels, 40 to 60
min per scan. Its 1 to 7 scans (2.5 on average) were aligned rigidly and averaged, so each monkey
entered the template once. No source gives the TR, TE, inversion time or flip angle. Ten other
macaques, scanned at 3 T in a stereotaxic apparatus, served to orient the template.

## Methods

The first NMT was made with AFNI (Cox, 1996) and ANTs: the subject averages were resampled from 0.5
to 0.25 mm, aligned rigidly to the D99 subject (Reveley et al., 2017), corrected with N4, and
averaged by iterative affine and nonlinear registration (ANTs `buildtemplateparallel.sh`) (Seidlitz
et al., 2018). For NMT v2, Jung et al. (2021) ran 4 iterations of nonlinear alignment and averaging,
the last averaging restricted, at each voxel, to the values between the 20th and 80th percentiles,
to keep outliers out. For this template, each scan also entered mirrored (62 volumes), and the right
hemisphere was then reflected onto the left, so that the template is exactly symmetric.

Affine registrations of NMT v1.2 to the ten stereotaxic scans gave a mean pitch of 12.7° (SD 1.5°),
by which the template was rotated. The origin is ear bar zero, where the midsagittal plane meets the
interaural line, and the midline lies on a voxel edge. The intensities were capped, corrected with
N4 (fit to white matter only), capped again and scaled to a maximum of 1024.

The masks of NMT v1.2 were warped to NMT v2 (AFNI `3dQwarp`), refined by hand and mirrored from the
right hemisphere. The tissue segmentation has five classes: CSF, cortical gray matter, subcortical
gray matter, white matter and "arterial blood vasculature". CIVET-macaque (Lepage et al., 2021) gave
most of the white matter, gray matter and CSF; the cerebellum and the subcortical gray matter were
drawn by hand, the latter, outside the cerebellum, from SARM regions; the vessels come from high
intensities and CIVET-macaque's vessel maps. At `res-1`, 115,710 voxels outside the brain mask have
a label (mostly CSF), and 90,204 inside it have none.

The cortical surfaces (white, pial, midthickness) come from CIVET-macaque: 40,962 vertices per
hemisphere, with vertex correspondence between white and pial, and semi-inflated versions for
display. Jung et al. recommend running CIVET-macaque for surface-based analyses. No source says
which CIVET run they come from (presumably the template's own surfaces, resampled to CIVET's
standard mesh, "rsl" in AFNI's names). Vertex i of the right surfaces is not the mirror image of
vertex i of the left (up to 2.9 mm apart), although the volume is symmetric.

Jung et al. (2021) acknowledge "the Intramural Research Program of the NIMH and NINDS (ZICMH002899
and ZICMH002888)"; both numbers carry the NIMH's "MH" code, so `Funding` gives both to the NIMH.

## Atlases

The Cortical Hierarchy Atlas of the Rhesus Macaque (CHARM; Jung et al., 2021) parcellates the cortex
at six levels, from the four lobes to 134 regions that follow D99.
[docs/atlases/CHARM.md](docs/atlases/CHARM.md) describes it, and the 8 hippocampal regions that its
tables keep although AFNI removed them from the images.

The Subcortical Atlas of the Rhesus Macaque (SARM; Hartig et al., 2021) parcellates the subcortex at
six levels, after the nomenclature of the Paxinos atlas of the rhesus monkey brain; it was drawn on
an ex vivo scan and refined on this template ([docs/atlases/SARM.md](docs/atlases/SARM.md)).

The D99 atlas (Reveley et al., 2017), version 1.2a, labels 197 cortical and subcortical regions;
Jung et al. (2021) warped it to NMT v2 and refined its cortical regions with the cortical gray
matter. [docs/atlases/D99.md](docs/atlases/D99.md) describes it and its terms of use.

## Files

The files come from AFNI's `NMT_v2.0_sym.tgz`, the release its changelog calls directory version 21
(2020-09-27): `res-1` is its "full-head" variant (`NMT_v2.0_sym_fh/`, 0.25 mm) and `res-2` its
"low-res" variant (`NMT_v2.0_sym_05mm/`, 0.5 mm). Jung et al. (2021) find the brain-focused field of
view of the "low-res" and "standard" variants "likely preferable for most uses of the NMT";
TemplateFlow does not hold the "standard" variant, at 0.25 mm. AFNI does not say how it made its 0.5
mm files. Oscar Esteban added the images and tables in December 2021 and the surfaces and meshes in
March 2022, without recording their source; they hold the data of that release.

The copies of 2021 held round(1e4 x / P99.9(x)) of AFNI's values x in the T1w images, with different
factors for the head and brain images, stored CHARM and D99 as uint8 (AFNI's are int16), and
labelled the coordinates as MNI152 space (NIfTI sform and qform codes 4). In December 2026 (see
`CHANGES`), the T1w images were written again with AFNI's integers (1 to 1025 for the head, 0 to
1024 for the brain; `scl_slope` 1), all images given codes 5 (template), as AFNI writes them, and
the 18 segmentations that were uint8 (CHARM, D99, tissues) stored as int16, labels unchanged; the
note in `LICENSE` now names this template's archive, not the asymmetric one.

TemplateFlow 2.0 renames the atlas levels `scale-1` to `scale-6` (were `desc-level1` to
`desc-level6`), the tissue segmentation `desc-tissues`, and the 831 meshes `_boundary.surf.gii`,
without the region index (`desc-k<N>`) that 827 of their former names held (all but the four lobes
of CHARM's level 1), whose suffix `.label.gii` was a misnomer. It removes the 5D images
`atlas-CHARM_dseg` and `atlas-SARM_dseg` and their tables, whose six volumes equal the level images,
converts AFNI's tables to BIDS columns, adds a table for the tissue segmentation, and corrects two
fields of `template_description.json`: the SARM preprint's DOI, which had lost its last digit
(templateflow/templateflow#207), and `Funding`, which gave ZICMH002888 to the NINDS and now gives
both numbers to the NIMH.

| Files | Content |
|---|---|
| `res-1` `T1w` | The template at 0.25 mm, full head (400 × 400 × 300 voxels) |
| `res-2` `T1w` | The template at 0.5 mm, brain-focused field of view (128 × 156 × 100 voxels) |
| `desc-brain_T1w` | The template, skull-stripped |
| `desc-brain_mask` | Brain mask, cerebellum included |
| `desc-tissues_dseg` | Tissue segmentation (`tpl-NMT31Sym_desc-tissues_dseg.tsv`) |
| `desc-GM_mask` | Cortical gray matter (AFNI: "cortical sheet mask") |
| `desc-cerebellum_mask`, `desc-ventricles_mask` | The cerebellum; "some of the ventricles" |
| `desc-hemi_mask` | Hemispheres, 1 and 2; no source says which is which: by their coordinates, 1 is the right hemisphere and 2 the left |
| `hemi-{L,R}_{white,pial,midthickness}.surf.gii` | Cortical surfaces; `desc-inf300`: semi-inflated (no source says what 300 counts) |
| `atlas-CHARM`, `atlas-SARM` (`scale-1` to `scale-6`), `atlas-D99` | The atlases: images, tables, and boundary meshes of CHARM and SARM regions |

## License

The template, CHARM and SARM are distributed under CC0 1.0 (`CC0-1.0`, in `LICENSE`), as
TemplateFlow has distributed them since 2021 (`template_description.json` said "Public Domain" until
TemplateFlow 2.0). This is TemplateFlow's choice: AFNI's pages and the NMT v2 package state no
license or terms for them. `LICENSE` adds TemplateFlow's note that the template derives from work of
US Government employees, with a public domain notice adapted from AFNI's
(https://github.com/afni/afni).

D99 is under `LicenseRef-D99` (`docs/licenses/LicenseRef-D99.txt`), from the README of D99 version
1.2a, the version Jung et al. (2021) warped
(https://afni.nimh.nih.gov/pub/dist/atlases/macaque/D99_Saleem/archive/macaqueatlas_1.2a/README.txt):
"Note the atlas dataset may not be modified or redistributed without prior consent from the
authors." The NMT v2 package states no terms for it.

## References

- Cox RW (1996). AFNI: Software for Analysis and Visualization of Functional Magnetic Resonance
  Neuroimages. Comput Biomed Res 29(3):162-173. https://doi.org/10.1006/cbmr.1996.0014
- Hartig R, Glen D, Jung B, Logothetis NK, Paxinos G, Garza-Villarreal EA, Messinger A, Evrard HC
  (2021). The Subcortical Atlas of the Rhesus Macaque (SARM) for neuroimaging. NeuroImage
  235:117996. https://doi.org/10.1016/j.neuroimage.2021.117996
- Horsley V, Clarke RH (1908). The structure and functions of the cerebellum examined by a new
  method. Brain 31(1):45-124. https://doi.org/10.1093/brain/31.1.45
- Jung B, Taylor PA, Seidlitz J, Sponheim C, Perkins P, Ungerleider LG, Glen D, Messinger A (2021).
  A comprehensive macaque fMRI pipeline and hierarchical atlas. NeuroImage 235:117997.
  https://doi.org/10.1016/j.neuroimage.2021.117997
- Lepage C, Wagstyl K, Jung B, Seidlitz J, Sponheim C, Ungerleider L, Wang X, Evans AC, Messinger A
  (2021). CIVET-Macaque: An automated pipeline for MRI-based cortical surface generation and
  cortical thickness in macaques. NeuroImage 227:117622.
  https://doi.org/10.1016/j.neuroimage.2020.117622
- Reveley C, Gruslys A, Ye FQ, Glen D, Samaha J, Russ BE, Saad Z, Seth AK, Leopold DA, Saleem KS
  (2017). Three-Dimensional Digital Template Atlas of the Macaque Brain. Cereb Cortex
  27(9):4463-4477. https://doi.org/10.1093/cercor/bhw248
- Seidlitz J, Sponheim C, Glen D, Ye FQ, Saleem KS, Leopold DA, Ungerleider L, Messinger A (2018). A
  population MRI brain template and analysis tools for the macaque. NeuroImage 170:121-131.
  https://doi.org/10.1016/j.neuroimage.2017.04.063
