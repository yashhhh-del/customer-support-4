# 📊 Excel File Upload Guide

## Overview

The AI Customer Support Agent now supports **XLSX and XLS file uploads** with intelligent processing capabilities!

## 🎯 What Can You Upload?

### Supported Excel File Types
- ✅ `.xlsx` (Excel 2007 and later)
- ✅ `.xls` (Excel 97-2003)
- ✅ `.xlsm` (Excel with macros)

### Maximum File Size
- 200 MB per file

## 🚀 How to Upload Excel Files

### Step 1: Navigate to Knowledge Base
1. Go to **📚 Knowledge Base** page
2. Click on **📤 Upload Content** tab

### Step 2: Upload Your File
1. Click **Browse files** or drag and drop
2. Select your Excel file (.xlsx or .xls)
3. Click **Process [filename]** button

### Step 3: Review Results
The system will automatically:
- Analyze all sheets in the workbook
- Detect data types (FAQs, Products, General Data)
- Extract searchable content
- Generate summary statistics

## 🎓 Smart Features

### 1. Automatic FAQ Detection

The system automatically detects FAQ sheets based on column names:

**Recognized Column Patterns:**
- `Question` / `Answer`
- `Q` / `A`
- `Query` / `Response`
- `FAQ` / `Answer`

**Example Excel Structure:**
```
| Question                        | Answer                              | Category      |
|---------------------------------|-------------------------------------|---------------|
| What is your warranty period?   | 1 year for manufacturing defects   | Product Info  |
| How do I track my order?        | Use the tracking link in your email| Shipping      |
```

**What Happens:**
1. System detects FAQ structure
2. Shows: "📋 Detected X FAQs in 'Sheet1'"
3. Offers to import FAQs with one click
4. FAQs become instantly searchable

### 2. Product Data Recognition

Automatically detects product catalogs with columns like:
- Product Name
- Price
- SKU/Code
- Description

**Example:**
```
| Product Name | Price | SKU    | Description          |
|--------------|-------|--------|----------------------|
| Widget Pro   | $99   | WP-001 | Premium widget       |
| Gadget Plus  | $149  | GP-002 | Advanced gadget      |
```

### 3. General Data Processing

For any other data:
- Extracts column names and data types
- Creates searchable text from all rows
- Stores metadata (rows, columns, sheets)

## 📋 Best Practices

### Organizing Your Excel Files

#### FAQ Sheet Format
```excel
Sheet: "Customer FAQs"
----------------------------------------
| Question          | Answer            | Category    | Language |
|-------------------|-------------------|-------------|----------|
| Your question     | Your answer       | Support     | English  |
```

**Tips:**
- Use clear column headers (Question, Answer)
- Include a Category column for better organization
- One FAQ per row
- Keep answers concise but complete

#### Product Catalog Format
```excel
Sheet: "Products"
----------------------------------------
| Product Name | Price | SKU   | Warranty | Features    |
|--------------|-------|-------|----------|-------------|
| Item 1       | $99   | A001  | 1 year   | Feature set |
```

**Tips:**
- Include all relevant product details
- Use consistent formatting
- Add warranty and features info
- Keep prices updated

#### Multiple Sheets
You can have multiple sheets in one workbook:
- Sheet 1: Customer FAQs
- Sheet 2: Product Catalog
- Sheet 3: Support Procedures

**All sheets will be processed!**

## 🔍 What Gets Extracted?

### From Every Excel File:
1. **Metadata:**
   - Total sheets
   - Sheet names
   - Row and column counts
   - Data types

2. **Searchable Content:**
   - Text from all cells
   - Column headers
   - Data relationships

3. **Structure:**
   - Detected patterns (FAQ, Product, etc.)
   - Sample data preview

### Special Extractions:

**For FAQ Sheets:**
- Question-answer pairs
- Categories
- Language markers

**For Product Sheets:**
- Product details
- Pricing information
- Feature lists

## 💡 Example Use Cases

### Use Case 1: Import Company FAQs
1. Create Excel with FAQ structure
2. Upload to Knowledge Base
3. System detects FAQs automatically
4. Click "Import FAQs"
5. All FAQs now available in chat!

### Use Case 2: Product Support
1. Upload product catalog Excel
2. System extracts product info
3. AI can answer product questions
4. Customers get instant specifications

### Use Case 3: Multi-Sheet Knowledge Base
1. One Excel file with multiple sheets:
   - FAQs
   - Products
   - Policies
   - Procedures
2. Upload once
3. All information indexed
4. Comprehensive knowledge base ready

## 🎯 After Upload

### View Your Data
1. Go to **📖 View Knowledge** tab
2. Find your Excel file
3. Expand to see:
   - Summary statistics
   - Detected content types
   - Sample data preview

### Using in Chat
Once uploaded:
- Chat AI can reference Excel data
- Answers based on spreadsheet content
- Automatic source attribution

### Managing Excel Files
- **View:** See all uploaded files
- **Search:** Find specific data
- **Delete:** Remove outdated files
- **Update:** Upload new versions

## 🔧 Advanced Tips

### Tip 1: Large Excel Files
For files with thousands of rows:
- System processes first 100 rows per sheet
- Keeps performance optimal
- Maintains accuracy

### Tip 2: Multiple Languages
Include language column:
```
| Question | Answer | Language |
|----------|--------|----------|
| Question | Answer | English  |
| Pregunta | Respuesta | Spanish |
```

### Tip 3: Categories
Use categories for better organization:
```
| Question | Answer | Category          |
|----------|--------|-------------------|
| Q1       | A1     | Technical Support |
| Q2       | A2     | Billing          |
| Q3       | A3     | Product Info     |
```

## ❓ Troubleshooting

### Issue: File Won't Upload
**Solutions:**
- Check file size (< 200MB)
- Verify file extension (.xlsx or .xls)
- Ensure file isn't password-protected
- Close file if open in Excel

### Issue: FAQs Not Detected
**Solutions:**
- Check column headers
- Use recognized patterns (Question/Answer)
- Ensure data is in rows (not columns)
- Remove empty rows

### Issue: Processing Error
**Solutions:**
- Check for corrupted data
- Remove formulas and use values
- Ensure consistent data types
- Try saving as new file

## 📊 Example Excel Templates

### Template 1: Basic FAQ
```
Download template structure:

Row 1: Question | Answer | Category
Row 2: What is...? | This is... | General
Row 3: How do I...? | You can... | Support
```

### Template 2: Product Catalog
```
Row 1: Product | Price | SKU | Description | Warranty
Row 2: Item A | $99 | A001 | Description | 1 year
Row 3: Item B | $149 | B002 | Description | 2 years
```

## 🎉 Benefits of Excel Upload

✅ **Quick Import**: Bulk upload FAQs from existing documents
✅ **Easy Maintenance**: Update Excel, re-upload
✅ **Team Collaboration**: Share Excel files across team
✅ **Version Control**: Keep historical versions
✅ **Familiar Format**: Use tools your team knows
✅ **Rich Data**: Include multiple data types
✅ **Scalable**: Handle hundreds of FAQs

## 🔄 Workflow Example

### Daily Support Update Workflow:
1. **Morning**: Download current FAQ Excel
2. **During Day**: Add new questions to Excel
3. **End of Day**: Upload updated Excel
4. **Automatic**: FAQs instantly available
5. **Next Day**: Repeat with latest version

## 📞 Need Help?

- Check main README.md for general documentation
- Review QUICKSTART.md for basics
- Test with sample data first
- Start with small files before large uploads

---

**Happy Uploading! Your knowledge base is now more powerful than ever! 📊✨**
