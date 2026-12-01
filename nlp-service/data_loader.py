"""
SchemeSaathi - Data Loader Module
=================================
This module is responsible for loading, validating, cleaning, and normalizing
the government welfare schemes dataset.

Features:
1. Flexible Column Mapping: Adapts to various dataset exports (Kaggle MyScheme,
   scraped CSVs, or API JSON).
2. Data Cleaning: Handles missing values (NaN/None), removes duplicate records,
   sanitizes invalid URLs, and strips HTML markup.
3. Fallback Dataset: Contains genuine, verified Indian Central and State Government
   Welfare Schemes if the full Kaggle dataset is not yet downloaded.
4. Kaggle Dataset Instructions: Explains how to acquire and load the 4,670+ schemes file.
"""

import os
import re
import json
import logging
import pandas as pd
from typing import List, Dict, Any, Optional

logger = logging.getLogger(__name__)

# Standard internal schema for all government schemes in SchemeSaathi
CANONICAL_COLUMNS = [
    "id",
    "scheme_name",
    "description",
    "benefits",
    "eligibility_criteria",
    "category",
    "beneficiary_group",
    "state",
    "application_procedure",
    "official_website"
]

# Common column variations found across different versions of Kaggle MyScheme datasets
COLUMN_ALIASES = {
    "scheme_name": [
        "scheme_name", "Scheme Name", "schemeName", "title", "Scheme_Name",
        "name", "Scheme", "scheme_title"
    ],
    "description": [
        "description", "Description", "brief_description", "briefDescription",
        "about_scheme", "details", "overview", "scheme_description", "About"
    ],
    "benefits": [
        "benefits", "Benefits", "benefit_details", "scheme_benefits",
        "financial_assistance", "Assistance", "benefit"
    ],
    "eligibility_criteria": [
        "eligibility_criteria", "Eligibility Criteria", "eligibility",
        "Eligibility", "criteria", "who_can_apply", "eligibilityCriteria"
    ],
    "category": [
        "category", "Category", "sector", "Sector", "scheme_category",
        "domain", "Department", "ministry"
    ],
    "beneficiary_group": [
        "beneficiary_group", "beneficiary", "beneficiary_type", "Beneficiary",
        "target_group", "beneficiaries", "Target", "Target Group"
    ],
    "state": [
        "state", "State", "level", "Level", "state_name", "State / UT",
        "state_or_ut", "State/UT", "geography"
    ],
    "application_procedure": [
        "application_procedure", "application_process", "Application Process",
        "how_to_apply", "procedure", "applicationProcedure", "Process"
    ],
    "official_website": [
        "official_website", "official_url", "url", "link", "website",
        "slug", "scheme_url", "Official Website", "Link"
    ]
}


def sanitize_url(raw_url: Any, slug: str = "") -> str:
    """
    Validates and normalizes web URLs.
    If the value is a relative slug, prefixes with the official MyScheme portal.
    """
    if pd.isna(raw_url) or not str(raw_url).strip():
        if slug and str(slug).strip() != "" and str(slug) != "nan":
            return f"https://www.myscheme.gov.in/schemes/{str(slug).strip()}"
        return ""
    
    url = str(raw_url).strip()
    if url.startswith("http://") or url.startswith("https://"):
        return url
    if url.startswith("www."):
        return f"https://{url}"
    if slug:
        return f"https://www.myscheme.gov.in/schemes/{slug}"
    return f"https://www.myscheme.gov.in/schemes/{url}"


def clean_cell_text(val: Any) -> str:
    """Safely converts cells to stripped strings, replacing NaN/None with empty string."""
    if pd.isna(val) or val is None:
        return ""
    text = str(val).strip()
    if text.lower() in ("nan", "none", "null", "n/a"):
        return ""
    # Strip HTML tags
    text = re.sub(r"<[^>]+>", " ", text)
    # Normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()
    return text


def map_dataframe_to_canonical(df: pd.DataFrame) -> pd.DataFrame:
    """
    Dynamically inspects the columns of the given DataFrame and maps them
    to SchemeSaathi's standardized canonical schema.
    """
    col_mapping = {}
    lower_to_orig = {col.lower().strip(): col for col in df.columns}

    for canonical_col, aliases in COLUMN_ALIASES.items():
        matched = False
        for alias in aliases:
            alias_lower = alias.lower().strip()
            if alias_lower in lower_to_orig:
                col_mapping[canonical_col] = lower_to_orig[alias_lower]
                matched = True
                break
        if not matched:
            col_mapping[canonical_col] = None

    normalized_data = []
    seen_names = set()

    for idx, row in df.iterrows():
        name_col = col_mapping.get("scheme_name")
        raw_name = row[name_col] if name_col and name_col in df.columns else f"Government Scheme {idx + 1}"
        scheme_name = clean_cell_text(raw_name)
        if not scheme_name:
            continue

        # Deduplicate records by normalized scheme name
        norm_key = scheme_name.lower()
        if norm_key in seen_names:
            continue
        seen_names.add(norm_key)

        def get_val(key: str) -> str:
            mapped_col = col_mapping.get(key)
            if mapped_col and mapped_col in df.columns:
                return clean_cell_text(row[mapped_col])
            return ""

        description = get_val("description")
        benefits = get_val("benefits")
        eligibility = get_val("eligibility_criteria")
        category = get_val("category") or "Social Welfare"
        beneficiary = get_val("beneficiary_group") or "Citizens of India"
        state = get_val("state") or "All India (Central)"
        app_proc = get_val("application_procedure")
        
        # Determine URL
        raw_url = get_val("official_website")
        slug_candidate = re.sub(r"[^a-zA-Z0-9]+", "-", scheme_name.lower()).strip("-")
        official_url = sanitize_url(raw_url, slug=slug_candidate)

        # If description is empty, synthesize a helpful overview from name & benefits
        if not description:
            description = f"Government welfare scheme: {scheme_name}. Benefits include {benefits or 'financial and social support for eligible beneficiaries'}."

        normalized_data.append({
            "id": len(normalized_data) + 1,
            "scheme_name": scheme_name,
            "description": description,
            "benefits": benefits or "Financial and institutional assistance as per government guidelines.",
            "eligibility_criteria": eligibility or "Indian citizens meeting specific category criteria.",
            "category": category,
            "beneficiary_group": beneficiary,
            "state": state,
            "application_procedure": app_proc or "Apply online through the official portal or designated Common Service Centers (CSC).",
            "official_website": official_url
        })

    return pd.DataFrame(normalized_data)


def get_verified_seed_schemes() -> List[Dict[str, Any]]:
    """
    Returns authentic, verified Indian Government Welfare Schemes directly from
    official portals (myscheme.gov.in, india.gov.in, pmindia.gov.in).
    Covers core sectors: Education, Agriculture, Healthcare, Housing, Women, Employment, Pension.
    """
    return [
        {
            "id": 1,
            "scheme_name": "Pradhan Mantri Kisan Samman Nidhi (PM-KISAN)",
            "description": "A Central Sector scheme to provide income support to all landholding farmers' families in the country to supplement their financial needs for procuring various inputs related to agriculture and allied activities.",
            "benefits": "Financial benefit of Rs 6000 per annum per family, payable in three equal four-monthly installments of Rs 2000 each directly transferred to bank accounts.",
            "eligibility_criteria": "All landholding farmer families having cultivable landholding in their names. Excludes institutional landholders, farmer families holding constitutional posts, and income tax payees.",
            "category": "Agriculture, Rural & Environment",
            "beneficiary_group": "Farmers",
            "state": "All India (Central)",
            "application_procedure": "Farmers can apply online on pmkisan.gov.in via Farmers Corner or visit local Common Service Centres (CSCs) with Aadhaar and land records.",
            "official_website": "https://pmkisan.gov.in"
        },
        {
            "id": 2,
            "scheme_name": "Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (PM-JAY)",
            "description": "World's largest government funded healthcare assurance scheme aimed at providing health cover to bottom 40 percent poor and vulnerable population.",
            "benefits": "Cashless health cover up to Rs 5 lakh per family per year for secondary and tertiary care hospitalization across empaneled public and private hospitals.",
            "eligibility_criteria": "Households identified based on deprivation and occupational criteria of Socio-Economic Caste Census 2011 (SECC 2011) for rural and urban areas.",
            "category": "Health & Wellness",
            "beneficiary_group": "Low Income Families, Vulnerable Citizens",
            "state": "All India (Central)",
            "application_procedure": "Eligible citizens can generate Ayushman Card at empaneled hospitals, CSC centers, or online via beneficiary.nha.gov.in using Aadhaar.",
            "official_website": "https://pmjay.gov.in"
        },
        {
            "id": 3,
            "scheme_name": "Pradhan Mantri Awas Yojana - Urban (PMAY-U)",
            "description": "A flagship mission by the Ministry of Housing and Urban Affairs to address urban housing shortage among EWS/LIG and MIG categories by ensuring a pucca house to all eligible urban households.",
            "benefits": "Interest subsidy up to 6.5% on housing loans, central assistance of Rs 1.5 lakh for new construction or enhancement of existing houses.",
            "eligibility_criteria": "Beneficiary family must not own a pucca house in their name anywhere in India. Family includes husband, wife, unmarried sons and/or unmarried daughters.",
            "category": "Housing & Shelter",
            "beneficiary_group": "Economically Weaker Section (EWS), Low Income Groups",
            "state": "All India (Central)",
            "application_procedure": "Apply online at pmaymis.gov.in or visit citizen service centers with Aadhaar, income certificate, and residence proof.",
            "official_website": "https://pmaymis.gov.in"
        },
        {
            "id": 4,
            "scheme_name": "Post-Matric Scholarship Scheme for SC Students",
            "description": "Centrally sponsored scholarship scheme to provide financial assistance to Scheduled Caste students studying at post-matriculation or post-secondary stage to enable them to complete their education.",
            "benefits": "Complete tuition fee waiver, maintenance allowance, study tour charges, thesis typing/printing charges, and book grant for professional courses.",
            "eligibility_criteria": "Students must belong to Scheduled Caste (SC) category and total family annual income from all sources must not exceed Rs 2.50 lakh per annum.",
            "category": "Education & Learning",
            "beneficiary_group": "SC Students, College Students",
            "state": "All India (Central)",
            "application_procedure": "Apply through the National Scholarship Portal (scholarships.gov.in) with caste certificate, income certificate, and academic marksheets.",
            "official_website": "https://scholarships.gov.in"
        },
        {
            "id": 5,
            "scheme_name": "Central Sector Scheme of Scholarship for College and University Students",
            "description": "Provides financial assistance to meritorious students from low income families to meet day-to-day expenses while pursuing higher education in colleges and universities.",
            "benefits": "Scholarship rate of Rs 12,000 per annum at graduation level for first 3 years and Rs 20,000 per annum at post-graduation level.",
            "eligibility_criteria": "Students who are above 80th percentile in successful candidates in relevant stream in Class 12 board exam. Family annual income must not exceed Rs 4.5 lakh.",
            "category": "Education & Learning",
            "beneficiary_group": "Meritorious College Students",
            "state": "All India (Central)",
            "application_procedure": "Eligible candidates apply online on the National Scholarship Portal (scholarships.gov.in) during the annual application window.",
            "official_website": "https://scholarships.gov.in"
        },
        {
            "id": 6,
            "scheme_name": "Pradhan Mantri Mudra Yojana (PMMY)",
            "description": "Provides collateral-free institutional credit up to Rs 10 lakh to micro and small enterprises for income generating activities in manufacturing, processing, trading, or service sector.",
            "benefits": "Loans classified into three categories: Shishu (up to Rs 50,000), Kishore (Rs 50,000 to Rs 5 lakh), and Tarun (Rs 5 lakh to Rs 10 lakh) with no collateral requirement.",
            "eligibility_criteria": "Any Indian citizen having a business plan for non-farm income generating activity such as manufacturing, processing, trading, or service sector.",
            "category": "Banking, Financial Services & Insurance",
            "beneficiary_group": "Entrepreneurs, Small Business Owners, Women",
            "state": "All India (Central)",
            "application_procedure": "Apply through any commercial bank, Regional Rural Bank (RRB), Small Finance Bank, or online via udyamimitra.in.",
            "official_website": "https://www.mudra.org.in"
        },
        {
            "id": 7,
            "scheme_name": "Sukanya Samriddhi Yojana (SSY)",
            "description": "A government-backed savings scheme launched under Beti Bachao Beti Padhao campaign targeted at parents of girl children to build a fund for future education and marriage expenses.",
            "benefits": "Attractive sovereign guaranteed interest rate (typically 8.2% per annum), Section 80C tax exemption on deposit, interest, and maturity amount (EEE status).",
            "eligibility_criteria": "Can be opened by legal guardian for a girl child from her birth till she attains age of 10 years. Maximum two accounts per family (with exception for twins).",
            "category": "Women and Child",
            "beneficiary_group": "Girl Child, Parents",
            "state": "All India (Central)",
            "application_procedure": "Open account at any post office branch or authorized public/private commercial bank with birth certificate of child and guardian KYC.",
            "official_website": "https://www.indiapost.gov.in"
        },
        {
            "id": 8,
            "scheme_name": "Stand Up India Scheme",
            "description": "Facilitates bank loans between Rs 10 lakh and Rs 1 crore to at least one Scheduled Caste (SC) or Scheduled Tribe (ST) borrower and at least one woman borrower per bank branch.",
            "benefits": "Composite loan (term loan and working capital) between Rs 10 lakh and Rs 1 crore for setting up greenfield enterprises in manufacturing, services, agri-allied or trading sector.",
            "eligibility_criteria": "SC/ST and/or women entrepreneurs above 18 years of age. In case of non-individual enterprises, 51% shareholding must be held by SC/ST or woman entrepreneur.",
            "category": "Business & Entrepreneurship",
            "beneficiary_group": "Women, SC/ST Entrepreneurs",
            "state": "All India (Central)",
            "application_procedure": "Apply online at standupmitra.in portal or directly approach nearby scheduled commercial bank branches.",
            "official_website": "https://www.standupmitra.in"
        },
        {
            "id": 9,
            "scheme_name": "Kisan Credit Card (KCC) Scheme",
            "description": "Aims to provide adequate and timely credit support from the banking system under single window to farmers for their cultivation and other needs including post-harvest expenses.",
            "benefits": "Short-term credit loans up to Rs 3 lakh at concessional interest rate of 4% per annum (with prompt repayment incentive of 3%), covering crop production and livestock.",
            "eligibility_criteria": "All farmers, individuals or joint borrowers who are owner cultivators, tenant farmers, oral lessees, sharecroppers, and Self Help Groups (SHGs).",
            "category": "Agriculture, Rural & Environment",
            "beneficiary_group": "Farmers, Dairy and Fishery Workers",
            "state": "All India (Central)",
            "application_procedure": "Submit KCC application form along with land ownership records, crop pattern details, and KYC documents at nearest bank branch.",
            "official_website": "https://myscheme.gov.in/schemes/kcc"
        },
        {
            "id": 10,
            "scheme_name": "Atal Pension Yojana (APY)",
            "description": "A guaranteed pension scheme for all Indian citizens in the unorganized sector to provide financial security in old age.",
            "benefits": "Guaranteed minimum monthly pension of Rs 1,000, Rs 2,000, Rs 3,000, Rs 4,000, or Rs 5,000 per month starting at age 60 until death, with return of corpus to nominee.",
            "eligibility_criteria": "All Indian citizens between 18 and 40 years having a savings bank account. Must not be an income taxpayer.",
            "category": "Social welfare & Empowerment",
            "beneficiary_group": "Unorganized Sector Workers, Senior Citizens",
            "state": "All India (Central)",
            "application_procedure": "Subscribe through savings bank account or post office branch by filling the APY registration form.",
            "official_website": "https://www.npscra.nsdl.co.in"
        },
        {
            "id": 11,
            "scheme_name": "Pradhan Mantri Matru Vandana Yojana (PMMVY)",
            "description": "A direct benefit transfer (DBT) scheme for pregnant women and lactating mothers for partial wage compensation and promotion of health seeking behavior.",
            "benefits": "Cash incentive of Rs 5,000 in two installments for first child, and Rs 6,000 for second child if girl child, deposited directly to bank account.",
            "eligibility_criteria": "Pregnant women and lactating mothers for first and second living child. Excludes women in regular employment with Central/State Government or PSUs.",
            "category": "Women and Child",
            "beneficiary_group": "Pregnant Women, Lactating Mothers",
            "state": "All India (Central)",
            "application_procedure": "Register at nearby Anganwadi Centre (AWC) or approved health facility, or apply online via pmmvy.wcd.gov.in.",
            "official_website": "https://pmmvy.wcd.gov.in"
        },
        {
            "id": 12,
            "scheme_name": "National Apprenticeship Promotion Scheme (NAPS)",
            "description": "A scheme to promote apprenticeship training and incentivize employers to engage apprentices, enhancing youth employability.",
            "benefits": "Stipend support where Government shares 25% of prescribed stipend up to Rs 1,500 per month per apprentice directly to bank accounts via DBT.",
            "eligibility_criteria": "Candidates who have completed Class 5, 8, 10, 12, ITI, Diploma, or Graduate degrees, minimum age 14 years (18 for hazardous occupations).",
            "category": "Skills & Employment",
            "beneficiary_group": "Unemployed Youth, ITI & Diploma Students",
            "state": "All India (Central)",
            "application_procedure": "Register on the National Apprenticeship portal (apprenticeshipindia.gov.in) and apply for apprenticeship vacancies.",
            "official_website": "https://www.apprenticeshipindia.gov.in"
        },
        {
            "id": 13,
            "scheme_name": "Pradhan Mantri Ujjwala Yojana (PMUY 2.0)",
            "description": "A flagship scheme to provide deposit-free LPG gas connections to adult women from poor households across India.",
            "benefits": "Deposit-free LPG connection including security deposit for cylinder, pressure regulator, safety hose, domestic gas consumer card, and free first refill with stove.",
            "eligibility_criteria": "Adult woman belonging to poor household (SC, ST, PMAY, Antyodaya Anna Yojana, Forest Dwellers, Most Backward Classes, or 14-point declaration).",
            "category": "Social welfare & Empowerment",
            "beneficiary_group": "BPL Families, Rural Women",
            "state": "All India (Central)",
            "application_procedure": "Apply online at pmuy.gov.in or submit enrollment form with Aadhaar and ration card at local LPG distributor.",
            "official_website": "https://www.pmuy.gov.in"
        },
        {
            "id": 14,
            "scheme_name": "National Social Assistance Programme - Indira Gandhi National Old Age Pension Scheme (IGNOAPS)",
            "description": "Provides monthly pension to destitute elderly citizens below poverty line to ensure social security and dignified living in old age.",
            "benefits": "Monthly pension of Rs 200 per month for persons aged 60-79 years, and Rs 500 per month for persons aged 80 years and above (states supplement with additional amounts).",
            "eligibility_criteria": "Age 60 years or higher, belonging to a household living below the poverty line (BPL) as per central/state BPL criteria.",
            "category": "Social welfare & Empowerment",
            "beneficiary_group": "Elderly, Senior Citizens, BPL",
            "state": "All India (Central)",
            "application_procedure": "Apply through local Block Development Officer (BDO), Municipal office, or online via state social welfare portals.",
            "official_website": "https://nsap.nic.in"
        },
        {
            "id": 15,
            "scheme_name": "Beti Bachao Beti Padhao (BBBP)",
            "description": "A national initiative to address declining Child Sex Ratio and promote education, survival, protection, and empowerment of the girl child.",
            "benefits": "Awareness campaigns, financial enablement through linked Sukanya Samriddhi Yojana, education incentives, and school enrollment drives.",
            "eligibility_criteria": "Girl children across all districts of India, especially focused on regions with low child sex ratios.",
            "category": "Women and Child",
            "beneficiary_group": "Girls, Families",
            "state": "All India (Central)",
            "application_procedure": "Implemented through District Collectors, schools, and Anganwadis. Enquire at local district women and child development offices.",
            "official_website": "https://wcd.nic.in"
        },
        {
            "id": 16,
            "scheme_name": "Kanyashree Prakalpa (West Bengal)",
            "description": "An award-winning conditional cash transfer scheme by Government of West Bengal aimed at improving the status and well-being of the girl child and preventing child marriage.",
            "benefits": "Annual scholarship (K1) of Rs 1,000 for unmarried girls aged 13-18 enrolled in classes 8-12, and a one-time grant (K2) of Rs 25,000 when turning 18 if still pursuing studies.",
            "eligibility_criteria": "Unmarried female students resident of West Bengal studying in recognized schools/colleges. Family income ceiling waived for girls with disabilities or inmates of homes.",
            "category": "Education & Learning",
            "beneficiary_group": "Girl Students",
            "state": "West Bengal",
            "application_procedure": "Applications are collected directly through schools and colleges in West Bengal and uploaded to wb.kanyashree.gov.in.",
            "official_website": "https://www.wbkanyashree.gov.in"
        },
        {
            "id": 17,
            "scheme_name": "Rythu Bandhu Scheme (Telangana)",
            "description": "Agriculture Investment Support Scheme to provide direct cash grants to farmers twice a year for purchasing agricultural inputs like seeds, fertilizers, and pesticides.",
            "benefits": "Financial assistance of Rs 5,000 per acre per season (Rs 10,000 per acre per year) directly credited to farmers' bank accounts.",
            "eligibility_criteria": "Resident farmers of Telangana holding pattadar passbooks for cultivable agricultural land.",
            "category": "Agriculture, Rural & Environment",
            "beneficiary_group": "Farmers, Landholders",
            "state": "Telangana",
            "application_procedure": "Eligible farmers are enrolled automatically based on Dharani land records through Agriculture Extension Officers.",
            "official_website": "https://rythubandhu.telangana.gov.in"
        },
        {
            "id": 18,
            "scheme_name": "Mo Bus & Mo Cycle Green Transport Scheme (Odisha)",
            "description": "Urban public mobility initiative providing affordable, sustainable, and smart commuter transport and cycling infrastructure in Odisha.",
            "benefits": "Subsidized bus travel passes for students and senior citizens, zero-emission electric bus connectivity, and free initial cycle rental for students.",
            "eligibility_criteria": "Citizens, students, and daily commuters in Bhubaneswar, Cuttack, and Puri urban areas.",
            "category": "Travel & Transportation",
            "beneficiary_group": "Students, Daily Commuters, Public",
            "state": "Odisha",
            "application_procedure": "Avail smart travel cards via Mo Bus mobile app or at major bus terminal counters with student ID.",
            "official_website": "https://crut.gov.in"
        },
        {
            "id": 19,
            "scheme_name": "Mukhyamantri Yuva Swarozgar Yojana (Uttar Pradesh)",
            "description": "Employment and self-reliance initiative by UP Government to provide subsidized loans and margin money support to educated unemployed youth to set up their own enterprises.",
            "benefits": "Loans up to Rs 25 lakh for industrial sector and Rs 10 lakh for service sector with 25% margin money subsidy (maximum Rs 6.25 lakh).",
            "eligibility_criteria": "Unemployed youth aged 18 to 40 years, resident of Uttar Pradesh, minimum qualification high school (Class 10 pass).",
            "category": "Skills & Employment",
            "beneficiary_group": "Unemployed Youth, Entrepreneurs",
            "state": "Uttar Pradesh",
            "application_procedure": "Apply online at diupmsme.upsdc.gov.in with project report, educational certificates, and Aadhaar card.",
            "official_website": "https://diupmsme.upsdc.gov.in"
        },
        {
            "id": 20,
            "scheme_name": "Free Laptop Distribution Scheme (Tamil Nadu)",
            "description": "Provides free laptops to students in government and government-aided higher secondary schools and arts/science/engineering colleges to bridge the digital divide.",
            "benefits": "Free branded laptop loaded with licensed educational software, operating system, and study materials.",
            "eligibility_criteria": "Students studying in government and government-aided schools and colleges in Tamil Nadu.",
            "category": "Education & Learning",
            "beneficiary_group": "Students",
            "state": "Tamil Nadu",
            "application_procedure": "Laptops are distributed through respective government school and college principals without separate fee.",
            "official_website": "https://www.tn.gov.in"
        }
    ]


class SchemeDataLoader:
    """
    Handles discovering, loading, and canonicalizing scheme datasets.
    """

    def __init__(self, data_dir: Optional[str] = None):
        if data_dir is None:
            # Default to 'data' folder relative to this script
            current_dir = os.path.dirname(os.path.abspath(__file__))
            self.data_dir = os.path.join(current_dir, "data")
        else:
            self.data_dir = data_dir
        
        os.makedirs(self.data_dir, exist_ok=True)
        self.dataset_file_path: Optional[str] = None
        self.is_real_kaggle_dataset: bool = False

    def find_dataset_file(self) -> Optional[str]:
        """
        Searches the data directory for any CSV or JSON file containing scheme data.
        Prioritizes files named 'schemes.csv', 'myscheme.csv', etc.
        """
        priority_names = [
            "schemes.csv",
            "myscheme.csv",
            "my_scheme.csv",
            "government_schemes.csv",
            "schemes_india.csv",
            "myscheme_india.csv"
        ]
        
        for name in priority_names:
            candidate = os.path.join(self.data_dir, name)
            if os.path.isfile(candidate) and os.path.getsize(candidate) > 100:
                self.is_real_kaggle_dataset = True
                return candidate
        
        # Scan for any other CSV in data_dir
        for fname in os.listdir(self.data_dir):
            if fname.lower().endswith(".csv") and not fname.startswith("canonical"):
                candidate = os.path.join(self.data_dir, fname)
                if os.path.getsize(candidate) > 100:
                    self.is_real_kaggle_dataset = True
                    return candidate
        
        return None

    def load_dataset(self) -> pd.DataFrame:
        """
        Loads the dataset:
        1. If a Kaggle CSV is present in data_dir, parses and maps it dynamically.
        2. If missing, loads the verified seed schemes and writes a canonical CSV.
        """
        found_file = self.find_dataset_file()
        
        if found_file:
            logger.info(f"Loading external dataset from {found_file}...")
            try:
                # Attempt reading with various encodings (utf-8, cp1252, latin1)
                for enc in ["utf-8", "utf-8-sig", "latin1", "cp1252"]:
                    try:
                        df_raw = pd.read_csv(found_file, encoding=enc)
                        break
                    except UnicodeDecodeError:
                        continue
                else:
                    df_raw = pd.read_csv(found_file, encoding="utf-8", errors="replace")

                logger.info(f"Loaded raw file with {len(df_raw)} rows and columns: {list(df_raw.columns)}")
                df_canonical = map_dataframe_to_canonical(df_raw)
                self.dataset_file_path = found_file
                self.is_real_kaggle_dataset = True
                logger.info(f"Mapped {len(df_canonical)} schemes to canonical schema.")
                return df_canonical
            except Exception as e:
                logger.error(f"Error reading external dataset file {found_file}: {e}. Falling back to verified seed data.")
        
        # If no external file was found, use verified seed dataset
        logger.info("External Kaggle dataset file not found. Loading verified seed government welfare schemes.")
        seed_records = get_verified_seed_schemes()
        df_canonical = pd.DataFrame(seed_records)
        
        # Save canonical seed CSV so Spring Boot / MySQL can also read it
        canonical_seed_path = os.path.join(self.data_dir, "schemes.csv")
        if not os.path.exists(canonical_seed_path):
            df_canonical.to_csv(canonical_seed_path, index=False, encoding="utf-8")
            logger.info(f"Created canonical seed dataset file at {canonical_seed_path}")
        
        self.dataset_file_path = canonical_seed_path
        self.is_real_kaggle_dataset = False
        return df_canonical

    def get_kaggle_download_instructions(self) -> Dict[str, str]:
        """
        Returns precise instructions for the student on how to download the Kaggle dataset.
        """
        return {
            "dataset_name": "MyScheme India — 4,670+ Government Welfare Schemes",
            "kaggle_url": "https://www.kaggle.com/datasets/elchemist/myscheme-india-4670-govt-welfare-schemes",
            "destination_directory": os.path.abspath(self.data_dir),
            "destination_filename": "schemes.csv",
            "instruction": (
                f"1. Download the dataset zip from Kaggle.\n"
                f"2. Extract the CSV file and rename it to 'schemes.csv'.\n"
                f"3. Place 'schemes.csv' into: {os.path.abspath(self.data_dir)}\n"
                f"4. Restart the NLP service or call POST /api/nlp/reload to re-index all 4,670+ schemes instantly."
            )
        }
