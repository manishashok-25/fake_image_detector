# AI-Based Fake Image Detection Software

This software implements digital forensic techniques for detecting manipulated images, as described in the project report.

## Features

- **EXIF Metadata Extraction**: Analyzes embedded metadata for signs of editing software
- **Error Level Analysis (ELA)**: Detects compression inconsistencies that indicate manipulation
- **Statistical Analysis**: Provides quantitative indicators of potential image tampering
- **Command-Line Interface**: Easy to use with any image file

## Requirements

- Python 3.7+
- PIL (Pillow)
- NumPy

## Installation

1. Ensure Python is installed on your system
2. Install required packages:
   ```
   pip install pillow numpy
   ```

## Usage

Run the detector on any image file:

```
python fake_image_detector.py path/to/your/image.jpg
```

### Example Output

```
🔍 AI-Based Fake Image Detection Tool
==================================================
Analyzing: sample_image.jpg

📊 EXIF Metadata Analysis:
------------------------------
ImageDescription: 
Make: Canon
Model: Canon EOS 5D Mark III
Software: Adobe Photoshop CS6
...

⚠️  Suspicious Metadata Found:
  - Editing software detected: Adobe Photoshop CS6

🔬 Error Level Analysis (ELA):
------------------------------
ELA image saved as: sample_image_ela.jpg

ELA Analysis Results:
Mean Difference: 12.45
Std Deviation: 18.67
Max Difference: 255
⚠️  MEDIUM manipulation probability: Moderate differences found
⚠️  High variance in differences suggests potential editing

💡 Recommendations:
--------------------
1. Examine the ELA image visually for bright patches (indicating manipulation)
2. Check for blurred edges, lighting mismatches, and shadow inconsistencies
3. Use reverse image search (Google Images) to verify originality
4. For professional analysis, use tools like FotoForensics.com

==================================================
Analysis Complete. Review results above for manipulation indicators.
```

## How It Works

### Metadata Analysis
Extracts EXIF data from the image file, looking for:
- Editing software signatures
- Inconsistent timestamps
- Camera information

### Error Level Analysis (ELA)
1. Saves the image at reduced JPEG quality (90%)
2. Compares the compressed version with the original
3. Highlights differences that indicate manipulation
4. Calculates statistics to quantify potential tampering

### Interpretation
- **High mean difference (>15)**: Strong indication of manipulation
- **Medium difference (10-15)**: Possible editing, requires visual inspection
- **Low difference (<10)**: Likely authentic image

## Limitations

- Cannot detect all types of advanced deepfakes
- Requires manual visual inspection of ELA results
- Metadata can be stripped from images
- Best used as part of a comprehensive forensic analysis

## Integration with Project Report

This software complements the manual techniques described in the project report. Use it alongside:
- Visual inspection
- Reverse image search
- Professional forensic tools

## License

Educational use only. Not for production or legal purposes without proper validation.