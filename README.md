# Lab 7: Discrete Fourier Transform

This is the first week of a two-week laboratory covering the Discrete Fourier Transform (DFT)
and the Fast Fourier Transform (FFT). This week introduces the DFT and the associated sampling
and windowing effects; Lab 8 continues the discussion and introduces the FFT.

Earlier labs used the Discrete-Time Fourier Transform (DTFT) extensively. While the DTFT is
very useful analytically, it usually cannot be evaluated exactly on a computer, because one
direction requires an infinite sum and the other requires the evaluation of an integral. The
DFT is a sampled version of the DTFT, and is therefore far better suited to numerical
evaluation.

## Getting Started

1. Git clone the repository.

2. Lab instructions can be found in [`lab7_instructions.pdf`](lab7_instructions.pdf), but the
   [`lab7_report.ipynb`](lab7_report.ipynb) should be your primary reference.

3. Open a new Terminal, run the command `jupyter notebook` and open `lab7_report.ipynb`.

4. Complete the lab report `lab7_report.ipynb`.

## Special Instructions

### Inserting Images

To insert an image (e.g. `image.png`) in your report:

1. Insert a new cell of type `Markdown`.
2. Enter the command `<img src="image.png">`.
3. To scale the inserted image to 60% for example, enter
   `<img src="image.png" style="width:60%;height:60%;">`.

## Submission

### Code Submission
Option1:

```bash
git add -A
git commit -m "update lab report"
git push
```

Option2:
Use Github Desktop

### Report Submission
1. Export your report as an HTML file, then print it as a PDF for uploading to Gradescope.
2. Submit a PDF copy of your report to [Gradescope](https://www.gradescope.com/).
