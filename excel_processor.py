"""
Enhanced Excel File Processor for Knowledge Base
Extracts and structures data from Excel files for AI processing
"""

import pandas as pd
from typing import Dict, List, Any

class ExcelProcessor:
    """Process Excel files and extract meaningful information for knowledge base"""
    
    def __init__(self):
        self.supported_extensions = ['.xlsx', '.xls', '.xlsm']
    
    def process_excel_file(self, file) -> Dict[str, Any]:
        """
        Process an Excel file and extract structured information
        
        Args:
            file: Uploaded file object
            
        Returns:
            Dictionary containing extracted information
        """
        try:
            # Read all sheets
            excel_file = pd.ExcelFile(file)
            sheet_names = excel_file.sheet_names
            
            result = {
                'sheets': {},
                'summary': {},
                'searchable_content': [],
                'metadata': {
                    'total_sheets': len(sheet_names),
                    'sheet_names': sheet_names
                }
            }
            
            # Process each sheet
            for sheet_name in sheet_names:
                df = pd.read_excel(file, sheet_name=sheet_name)
                
                sheet_info = self._process_sheet(df, sheet_name)
                result['sheets'][sheet_name] = sheet_info
                
                # Add to searchable content
                result['searchable_content'].extend(sheet_info['searchable_text'])
            
            # Generate summary
            result['summary'] = self._generate_summary(result)
            
            return result
            
        except Exception as e:
            return {
                'error': str(e),
                'searchable_content': []
            }
    
    def _process_sheet(self, df: pd.DataFrame, sheet_name: str) -> Dict[str, Any]:
        """Process a single sheet and extract information"""
        
        sheet_info = {
            'name': sheet_name,
            'rows': len(df),
            'columns': len(df.columns),
            'column_names': df.columns.tolist(),
            'data_types': df.dtypes.to_dict(),
            'sample_data': df.head(5).to_dict('records'),
            'searchable_text': []
        }
        
        # Create searchable text from data
        for idx, row in df.iterrows():
            row_text = f"{sheet_name}: " + " | ".join([f"{col}: {val}" for col, val in row.items() if pd.notna(val)])
            sheet_info['searchable_text'].append(row_text)
            
            # Limit to first 100 rows for performance
            if idx >= 100:
                break
        
        # Detect if this looks like a FAQ sheet
        if self._looks_like_faq(df):
            sheet_info['type'] = 'faq'
            sheet_info['faqs'] = self._extract_faqs(df)
        
        # Detect if this looks like product data
        elif self._looks_like_products(df):
            sheet_info['type'] = 'products'
            sheet_info['products'] = self._extract_products(df)
        
        else:
            sheet_info['type'] = 'general_data'
        
        return sheet_info
    
    def _looks_like_faq(self, df: pd.DataFrame) -> bool:
        """Detect if DataFrame looks like FAQ data"""
        columns = [col.lower() for col in df.columns]
        
        faq_indicators = [
            ('question', 'answer'),
            ('q', 'a'),
            ('query', 'response'),
            ('faq', 'answer')
        ]
        
        for q_col, a_col in faq_indicators:
            if any(q_col in col for col in columns) and any(a_col in col for col in columns):
                return True
        
        return False
    
    def _extract_faqs(self, df: pd.DataFrame) -> List[Dict[str, str]]:
        """Extract FAQs from DataFrame"""
        columns = [col.lower() for col in df.columns]
        
        # Find question and answer columns
        q_col = None
        a_col = None
        
        for col in df.columns:
            col_lower = col.lower()
            if 'question' in col_lower or col_lower == 'q' or 'query' in col_lower:
                q_col = col
            elif 'answer' in col_lower or col_lower == 'a' or 'response' in col_lower:
                a_col = col
        
        faqs = []
        if q_col and a_col:
            for idx, row in df.iterrows():
                if pd.notna(row[q_col]) and pd.notna(row[a_col]):
                    faqs.append({
                        'question': str(row[q_col]),
                        'answer': str(row[a_col]),
                        'category': row.get('category', 'General') if 'category' in df.columns else 'General'
                    })
        
        return faqs
    
    def _looks_like_products(self, df: pd.DataFrame) -> bool:
        """Detect if DataFrame looks like product data"""
        columns = [col.lower() for col in df.columns]
        
        product_indicators = ['product', 'item', 'name', 'price', 'sku', 'code']
        
        matches = sum(1 for indicator in product_indicators if any(indicator in col for col in columns))
        
        return matches >= 2
    
    def _extract_products(self, df: pd.DataFrame) -> List[Dict[str, Any]]:
        """Extract product information from DataFrame"""
        products = []
        
        for idx, row in df.iterrows():
            product = {col: val for col, val in row.items() if pd.notna(val)}
            products.append(product)
            
            # Limit to first 100 products
            if idx >= 100:
                break
        
        return products
    
    def _generate_summary(self, result: Dict) -> str:
        """Generate a human-readable summary of the Excel file"""
        total_rows = sum(sheet['rows'] for sheet in result['sheets'].values())
        total_cols = sum(sheet['columns'] for sheet in result['sheets'].values())
        
        summary = f"Excel file with {result['metadata']['total_sheets']} sheet(s):\n"
        
        for sheet_name, sheet_info in result['sheets'].items():
            summary += f"\n• {sheet_name}: {sheet_info['rows']} rows, {sheet_info['columns']} columns"
            summary += f" (Type: {sheet_info.get('type', 'general_data')})"
            
            if sheet_info.get('type') == 'faq':
                summary += f"\n  - Contains {len(sheet_info.get('faqs', []))} FAQ entries"
            elif sheet_info.get('type') == 'products':
                summary += f"\n  - Contains {len(sheet_info.get('products', []))} product entries"
        
        summary += f"\n\nTotal: {total_rows} rows across all sheets"
        
        return summary

# Example usage
"""
processor = ExcelProcessor()
result = processor.process_excel_file(uploaded_file)

# Access results
print(result['summary'])
print(result['searchable_content'][:5])  # First 5 searchable items

# If FAQs detected
if result['sheets']['Sheet1']['type'] == 'faq':
    faqs = result['sheets']['Sheet1']['faqs']
    for faq in faqs:
        print(f"Q: {faq['question']}")
        print(f"A: {faq['answer']}")
"""
