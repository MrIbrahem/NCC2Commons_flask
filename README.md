# NCC2Commons

A Wikimedia Toolforge web application that imports files from [NC Commons](https://nccommons.org) into [Wikimedia Commons](https://commons.wikimedia.org) using authenticated MediaWiki OAuth 1.0a identity.

## Overview

NCC2Commons simplifies the process of transferring medical imaging files from NC Commons (a specialized MediaWiki site) to Wikimedia Commons. The tool:

1. Authenticates users via MediaWiki OAuth 1.0a
2. Extracts file references from NC Commons page wikitext
3. Downloads files from NC Commons
4. Transforms wikitext metadata (adds source links, handles licenses, rewrites categories)
5. Uploads files to Wikimedia Commons with proper attribution

**Author:** Mr. Ibrahem  
**Live deployment:** https://ncc2commons.toolforge.org/  
**Keywords:** commons, nccommons

## Features

- **OAuth 1.0a Authentication:** Secure login via Wikimedia Commons
- **Batch File Import:** Extract and import multiple files from a single page
- **Automatic Metadata Transformation:**
  - Source link injection
  - License handling (e.g., `{{PD-medical}}` conversion)
  - Category rewriting
- **Client-Driven Upload Loop:** Sequential file processing with progress tracking
- **jQuery UI Autocomplete:** Quick page title selection

## Installation

### Requirements
- Python 3.13

### Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd NCC2Commons
   ```

2. **Install dependencies:**
   ```bash
   
   ```

## Usage

1. **Login:** Click "Login" to authenticate with Wikimedia Commons
2. **Enter page title:** Type an NC Commons page title (e.g., a Radiopaedia case)
3. **Get files:** 
4. **Review files:** 
5. **Start import:** 
6. **Monitor progress:** Watch the status table as files are processed

## Architecture

### Application Structure

### Key Components

- **Authentication:** MediaWiki OAuth 1.0a with encrypted cookie storage
- **File Processing:** Wikitext parsing, license handling, category rewriting
- **Upload Workflow:** Client-driven sequential uploads with progress tracking
- **Frontend:** jQuery, Bootstrap 5, jQuery UI

## Deployment

### Toolforge Deployment

```bash
webservice python3.13 start
```

### Environment Variables

## Testing

```bash
pytest
```

## Configuration Reference

| Parameter | Description |
|-----------|-------------|


## Dependencies

## License

This project is deployed on Wikimedia Toolforge and follows Wikimedia Foundation policies.

## Links

- **Live tool:** https://ncc2commons.toolforge.org/
- **NC Commons:** https://nccommons.org
- **Wikimedia Commons:** https://commons.wikimedia.org
- **Toolforge:** https://toolforge.org
