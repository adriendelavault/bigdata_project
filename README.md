# Road Traffic Accident Severity Analysis

**Authors:** DELAVAULT Adrien; [second author: surname, first name]

**Prerequisites:** SSPCloud Onyxia, Jupyter-pyspark (chart 3.2.10, observed Spark 4.3.0), Python, s3fs, S3 credentials injected by Onyxia, DuckDB (installed in notebook).

**Dataset:** Road Traffic Accident Dataset of Addis Ababa City, [Mendeley Data](https://data.mendeley.com/datasets/xytv86278f/2), CC BY 4.0 (verify on source before submission), downloaded 2026-11-29 (confirm), 4,302,433 bytes; 12,316 rows, 32 columns. Download `RTA Dataset.csv` from the source, not the cleaned version.

**Problem:** How are environmental conditions, time-related factors and road characteristics associated with accident severity? Severe accidents include serious and fatal injuries. The analysis is descriptive, not causal.

**S3 paths:** bucket `adriendlvt`; raw `bigdata_project/raw/RTA Dataset.csv`; processed `bigdata_project/processed/accidents_clean/` and `bigdata_project/processed/severity_analysis/`.

**Reproduction:**
1. Launch Jupyter-pyspark with default S3 configuration and local Spark; upload the raw CSV via Data Storage to the raw path above in your own bucket.
2. Upload `src/bigdata_pipeline.ipynb` into JupyterLab. In a terminal run `export BIGDATA_BUCKET=your_bucket` if launching your own Jupyter process, or edit the bucket default in the notebook's second cell before running.
3. Open the notebook, select Python 3 and run all cells in order (Kernel > Restart Kernel and Run All Cells for a restart). If DuckDB installation requires a restart, restart and run all again. Output prefixes are overwritten; raw data is untouched.
4. Check 12,316 rows, 1,901 severe cases, 59 analytical rows and `Independent verification: PASSED`. Benchmark timings vary by run. See `evidence/` for execution traces.
