# ANPR Car Check

## Overview
This project aims to develop an Automatic Number Plate Recognition (ANPR) system using a YoloV11n model. The system will be trained to recognize car number plates and utilize EasyOCR to read the letters and numbers from the plates.

## Features
- **YoloV11n Model**: Retraining the YoloV11n model for accurate number plate detection.
- **EasyOCR Integration**: Using EasyOCR to extract text from recognized number plates.
- **Public API Integration**: Connecting with public APIs to gather vehicle information, including:
    - MOT validity
    - Tax status
    - Insurance status via AskMID
- **CLI Interface**: 
    - `cliANPR.py`: Command-line interface for interacting with the ANPR system.
    - `trainYOLO.py`: Script to train the pre-trained YoloV11n model.
    - `videoANPR.py`: Continuous ANPR surveillance with labels indicating vehicle details status.
    - `readPlate.py`: EasyOCR script for reading plates (test script).

## Installation
1. Clone the repository:
    ```bash
    git clone https://github.com/NotKrystian/ANPR-CarCheck.git
    ```
2. Navigate to the project directory:
    ```bash
    cd ANPR-CarCheck
    ```
3. Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage
1. Run the training script to retrain the YoloV11n model.
2. Use the EasyOCR script to read number plates from images.
3. Connect to the public APIs to retrieve vehicle information.
4. Utilize the CLI interface for various functionalities.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments
- YoloV11n for object detection
- EasyOCR for optical character recognition
- Public APIs for vehicle information
