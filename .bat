@echo off
:: Create the main project directory
mkdir "CodeAlpha_Unemployment_Analysis"
cd "CodeAlpha_Unemployment_Analysis"

:: Create the internal subdirectories
mkdir "dataset"
mkdir "images"

:: Create the placeholder dataset file
type nul > "dataset\Unemployment in India.csv"

:: Create the code, configuration, and documentation templates
type nul > "unemployment_analysis.py"
type nul > "README.md"
type nul > "requirements.txt"

echo Unemployment Analysis structure created successfully!
echo Note: Please replace 'dataset\Unemployment in India.csv' with your actual CSV file data.
pause