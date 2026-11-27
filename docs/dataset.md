- PAN13 Originality: Text Alignment — https://zenodo.org/records/3715980
- PAN14 Text Alignment — https://zenodo.org/records/3716022
- PAN page: https://pan.webis.de/data.html

Download: `python scripts/download_pan.py --corpus pan13 --out data`

Expected layout (verify after extraction; folder names can differ per release):

    <corpus>/susp/*.txt              suspicious documents
    <corpus>/src/*.txt               source documents
    <corpus>/01-no-plagiarism/*.xml  pairs with no plagiarism
    <corpus>/05-summary-obfuscation/*.xml  pairs with summary obfuscation (idea plagiarism)

Pair file names look like `suspicious-document00001-source-document00002.xml`.
Please respect the dataset license/terms on Zenodo. Do not commit the data.