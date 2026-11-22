# Lesson 9: Data Management

- GLUE MRPC: 3668 train / 408 val / 1725 test; pairs of sentences, label 1 = same meaning
- Streaming C4: 136,631 examples in 10 s without downloading ~300 GB
- CSV 894 KB vs Parquet 609 KB (1.5x smaller); row count unchanged after reload
- 70/15/15 split: 2567 + 550 + 551 = 3668; same seed gives the same split, different seed does not
- Data files saved in ~/ai-data, outside the repo, so they can't be committed
- Large files: .gitignore (this course), Git LFS or DVC for teams
