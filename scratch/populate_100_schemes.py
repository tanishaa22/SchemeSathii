"""
Script to generate 100 genuine Indian government welfare schemes across all key categories,
update nlp-service/data/schemes.csv, and synchronize directly to MySQL schemesaathi_db.
"""

import os
import sys
import datetime
import pandas as pd

# 100 Comprehensive, Genuine Government Schemes Dataset
SCHEMES_100 = [
    # =========================================================================
    # 1. AGRICULTURE, FARMING & RURAL (15 Schemes)
    # =========================================================================
    {
        "id": 1,
        "scheme_name": "Pradhan Mantri Kisan Samman Nidhi (PM-KISAN)",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Small & Marginal Farmers, Cultivators",
        "state": "All India (Central)",
        "description": "PM-KISAN is a central sector welfare initiative providing income support to all landholding farmer families across India to supplement financial needs for agricultural inputs and domestic expenses.",
        "benefits": "Direct benefit transfer of Rs 6,000 per year paid in three equal four-monthly installments of Rs 2,000 directly into Aadhaar-seeded bank accounts.",
        "eligibility_criteria": "All landholding farmer families with cultivable land in their names. Institutional landholders and high-income tax-paying individuals are excluded.",
        "application_procedure": "Online registration via pmkisan.gov.in or Common Service Centres (CSC) with Aadhaar, land ownership records, and bank account details.",
        "official_website": "https://pmkisan.gov.in"
    },
    {
        "id": 2,
        "scheme_name": "Kisan Credit Card (KCC) Scheme",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Farmers, Tenant Farmers, Dairy & Fishery Workers",
        "state": "All India (Central)",
        "description": "KCC provides timely credit to farmers to meet cultivation expenses, post-harvest expenses, crop insurance, maintenance of farm assets, and allied agricultural activities.",
        "benefits": "Short-term crop credit limit up to Rs 3 Lakh at an effective subsidized interest rate of 4% per annum with prompt repayment incentive.",
        "eligibility_criteria": "Individual or joint borrowers, owner cultivators, tenant farmers, oral lessees, sharecroppers, and Self Help Groups of farmers.",
        "application_procedure": "Submit one-page application form at commercial banks, RRBs, or cooperative banks with land cultivation proof and KYC documents.",
        "official_website": "https://myscheme.gov.in/schemes/kcc"
    },
    {
        "id": 3,
        "scheme_name": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Farmers Growing Notified Crops",
        "state": "All India (Central)",
        "description": "Comprehensive yield-based crop insurance coverage against non-preventable natural risks like drought, flood, pests, unseasonal rain, and landslides.",
        "benefits": "Full insurance claim payout against crop loss; low uniform farmer premium of 2% for Kharif, 1.5% for Rabi, and 5% for annual commercial/horticultural crops.",
        "eligibility_criteria": "All farmers including sharecroppers and tenant farmers growing notified crops in notified areas.",
        "application_procedure": "Enroll via National Crop Insurance Portal (pmfby.gov.in), commercial banks, or nearest Common Service Centre before seasonal cut-off dates.",
        "official_website": "https://pmfby.gov.in"
    },
    {
        "id": 4,
        "scheme_name": "Pradhan Mantri Krishi Sinchayee Yojana (PMKSY)",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Farmers, Agricultural Landholders",
        "state": "All India (Central)",
        "description": "Focuses on 'Har Khet Ko Pani' and 'Per Drop More Crop' by providing micro-irrigation systems, drip irrigation, and sprinkler technology to improve water efficiency.",
        "benefits": "Subsidies ranging from 45% to 55% of the total system cost for installing drip and sprinkler irrigation equipment on farm lands.",
        "eligibility_criteria": "Farmers owning agricultural land with access to a viable water source. Priority given to small and marginal farmers.",
        "application_procedure": "Apply through the State Department of Agriculture / Horticulture online portal with land records and bank account details.",
        "official_website": "https://pmksy.gov.in"
    },
    {
        "id": 5,
        "scheme_name": "Rythu Bandhu Scheme",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Farmers, Agricultural Landowners",
        "state": "Telangana",
        "description": "Telangana government's pioneer agricultural investment support scheme providing direct financial grants to landholding farmers for seeds, fertilizers, and field preparation.",
        "benefits": "Rs 10,000 per acre per year (Rs 5,000 per acre per season for Kharif and Rabi) deposited directly into farmer bank accounts.",
        "eligibility_criteria": "Resident farmers of Telangana holding agricultural land certified by digital Pattadar Passbooks.",
        "application_procedure": "Automatic direct benefit transfer based on certified land records verified by village revenue officers and the Dharani portal.",
        "official_website": "https://rythubandhu.telangana.gov.in"
    },
    {
        "id": 6,
        "scheme_name": "KALIA Scheme (Krushak Assistance for Livelihood and Income Augmentation)",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Small Farmers, Marginal Farmers, Landless Agricultural Labourers",
        "state": "Odisha",
        "description": "Comprehensive welfare package for farmers and landless agricultural workers covering financial support for cultivation, livelihood support, and life insurance.",
        "benefits": "Financial assistance of Rs 10,000 per family for cultivation inputs and Rs 12,500 for landless households for goat rearing, poultry, and apiculture.",
        "eligibility_criteria": "Small and marginal farmers and permanent landless agricultural households of Odisha. Government servants and tax payers are excluded.",
        "application_procedure": "Online verification and registration on kalia.odisha.gov.in or through local Gram Panchayat offices.",
        "official_website": "https://kalia.odisha.gov.in"
    },
    {
        "id": 7,
        "scheme_name": "Soil Health Card Scheme",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "All Farmers across India",
        "state": "All India (Central)",
        "description": "Issues soil health cards to farmers containing nutrient status of their agricultural land (N, P, K, micro-nutrients) and customized fertilizer dosage recommendations.",
        "benefits": "Free soil testing and customized advisory card issued every 2 years, reducing chemical fertilizer costs and improving crop yields.",
        "eligibility_criteria": "All agricultural landholding farmers across all states and union territories in India.",
        "application_procedure": "Soil samples collected by local agriculture department officials and tested at designated soil testing laboratories.",
        "official_website": "https://soilhealth.dac.gov.in"
    },
    {
        "id": 8,
        "scheme_name": "Paramparagat Krishi Vikas Yojana (PKVY)",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Organic Farming Clusters, Farmers",
        "state": "All India (Central)",
        "description": "Promotes chemical-free organic farming through cluster approach and Participatory Guarantee System (PGS) certification.",
        "benefits": "Financial assistance of Rs 50,000 per hectare over three years, of which 62% (Rs 31,000) is given directly for organic inputs (seeds, bio-fertilizers).",
        "eligibility_criteria": "Farmers forming clusters of 20 hectares or 50 farmers willing to practice certified organic farming methods.",
        "application_procedure": "Apply through District Agriculture Officer or State Nodal Agency for organic farming certification.",
        "official_website": "https://pgsindia-ncof.gov.in"
    },
    {
        "id": 9,
        "scheme_name": "National Agriculture Market (e-NAM)",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Farmers, FPOs, Traders, Commission Agents",
        "state": "All India (Central)",
        "description": "Pan-India electronic trading portal networking existing APMC mandis to create a unified national market for agricultural commodities.",
        "benefits": "Direct transparent electronic bidding, elimination of middlemen, accurate weighing, online payment to farmer accounts, and broader market access.",
        "eligibility_criteria": "Any farmer or farmer producer organization (FPO) registered with an APMC mandi integrated with e-NAM.",
        "application_procedure": "Register on enam.gov.in or via mobile application with bank passbook and Aadhaar details.",
        "official_website": "https://enam.gov.in"
    },
    {
        "id": 10,
        "scheme_name": "Pradhan Mantri Matsya Sampada Yojana (PMMSY)",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Fishers, Fish Farmers, Self Help Groups, Aquaculture Entrepreneurs",
        "state": "All India (Central)",
        "description": "Flagship scheme for sustainable development of fisheries sector, modernization of marine and inland aquaculture infrastructure, and post-harvest management.",
        "benefits": "Financial subsidy of 40% for general category and 60% for women, SC/ST beneficiaries on establishment of biofloc, ponds, hatcheries, and refrigerated vehicles.",
        "eligibility_criteria": "Fishers, fish farmers, fish workers, SHGs, joint liability groups, and fisheries cooperatives.",
        "application_procedure": "Submit Detailed Project Report (DPR) online on pmmsy.dof.gov.in or through District Fisheries Office.",
        "official_website": "https://pmmsy.dof.gov.in"
    },
    {
        "id": 11,
        "scheme_name": "Sub-Mission on Agricultural Mechanization (SMAM)",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Small & Marginal Farmers, Custom Hiring Centers",
        "state": "All India (Central)",
        "description": "Promotes agricultural mechanization by providing financial subsidies on farm equipment like tractors, rotavators, power tillers, and laser land levelers.",
        "benefits": "Subsidies up to 40% to 50% on purchase of farm machinery, and up to 80% project cost assistance for establishing Custom Hiring Centres (CHC).",
        "eligibility_criteria": "Individual farmers with preference to small, marginal, SC, ST, and women farmers.",
        "application_procedure": "Apply on the Direct Benefit Transfer in Agricultural Mechanization portal (agrimachinery.nic.in).",
        "official_website": "https://agrimachinery.nic.in"
    },
    {
        "id": 12,
        "scheme_name": "YSR Rythu Bharosa",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Farmer Families, Tenant Farmers",
        "state": "Andhra Pradesh",
        "description": "Welfare scheme of Andhra Pradesh providing seasonal investment assistance to landowning and tenant farmers belonging to SC, ST, BC, and minority communities.",
        "benefits": "Annual financial aid of Rs 13,500 per farmer family (including PM-KISAN matching funds) disbursed before sowing seasons.",
        "eligibility_criteria": "Farmer families of Andhra Pradesh owning cultivable land, and eligible registered tenant farmers.",
        "application_procedure": "Enrolled through Rythu Bharosa Kendras (RBKs) at village secretariats with Aadhaar and revenue records.",
        "official_website": "https://ysrrythubharosa.ap.gov.in"
    },
    {
        "id": 13,
        "scheme_name": "Rashtriya Krishi Vikas Yojana (RKVY-RAFTAAR)",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Agri-startups, Agri-entrepreneurs, Farmers",
        "state": "All India (Central)",
        "description": "Incentivizes public and private investment in agriculture, agribusiness incubation, pre-seed and seed funding for technological agricultural solutions.",
        "benefits": "Grant-in-aid up to Rs 5 Lakh for ideation stage and up to Rs 25 Lakh for seed stage agricultural startups and technological innovations.",
        "eligibility_criteria": "Indian farmers, agri-startups, graduates, and innovators working on agricultural supply chain and farm productivity solutions.",
        "application_procedure": "Apply through designated Knowledge Partners (KPs) and RKVY Agribusiness Incubators (R-ABIs) across India.",
        "official_website": "https://rkvy.nic.in"
    },
    {
        "id": 14,
        "scheme_name": "Bhavantar Bhugtan Yojana",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Farmers Growing Oilseeds and Pulses",
        "state": "Madhya Pradesh",
        "description": "Price deficiency payment scheme where the government compensates farmers if the market selling price falls below the Minimum Support Price (MSP).",
        "benefits": "Direct cash transfer of the price difference between MSP and the modal market price into the farmer's bank account.",
        "eligibility_criteria": "Registered farmers of Madhya Pradesh who sell designated crops in notified APMC mandis.",
        "application_procedure": "Register on the MP e-Uparjan portal before crop harvest and submit mandi sale slips.",
        "official_website": "https://mpeuparjan.nic.in"
    },
    {
        "id": 15,
        "scheme_name": "Agriculture Infrastructure Fund (AIF)",
        "category": "Agriculture, Farming & Rural",
        "beneficiary_group": "Primary Agricultural Credit Societies, FPOs, Agri-entrepreneurs",
        "state": "All India (Central)",
        "description": "Medium-to-long term debt financing facility for investment in viable projects for post-harvest management infrastructure and community farming assets.",
        "benefits": "3% interest subvention per annum on bank loans up to Rs 2 Crore for a maximum period of 7 years, along with credit guarantee coverage.",
        "eligibility_criteria": "Farmers, FPOs, PACS, agricultural entrepreneurs, and startups building cold storages, warehouses, and processing units.",
        "application_procedure": "Online application via the AIF national portal (agriinfra.dac.gov.in).",
        "official_website": "https://agriinfra.dac.gov.in"
    },

    # =========================================================================
    # 2. HEALTH & WELLNESS (15 Schemes)
    # =========================================================================
    {
        "id": 16,
        "scheme_name": "Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (PM-JAY)",
        "category": "Health & Wellness",
        "beneficiary_group": "Economically Vulnerable Families, Poor Citizens",
        "state": "All India (Central)",
        "description": "World's largest government-funded health assurance scheme providing cashless hospital secondary and tertiary medical care across empaneled public and private hospitals.",
        "benefits": "Free cashless health insurance coverage up to Rs 5 Lakh per family per year covering surgeries, treatments, medicines, diagnostic tests, and hospitalization.",
        "eligibility_criteria": "Families identified in SECC 2011 database (deprived rural and designated occupational urban categories). No cap on family size or age.",
        "application_procedure": "Verify eligibility on beneficiary.nha.gov.in or visit any empaneled hospital / CSC with Aadhaar to generate Ayushman Golden Card.",
        "official_website": "https://pmjay.gov.in"
    },
    {
        "id": 17,
        "scheme_name": "Pradhan Mantri Bhartiya Janaushadhi Pariyojana (PMBJP)",
        "category": "Health & Wellness",
        "beneficiary_group": "All Citizens, Patients needing affordable medicines",
        "state": "All India (Central)",
        "description": "Provides high-quality generic medicines, medical devices, and surgical equipment at prices 50% to 90% cheaper than branded pharmaceutical alternatives.",
        "benefits": "Availability of over 1,900 essential medicines, 290 surgical equipment, and sanitary napkins (Rs 1 per pad) through Jan Aushadhi Kendras.",
        "eligibility_criteria": "Open to all Indian citizens without any income or category restrictions.",
        "application_procedure": "Purchase directly from any of the 10,000+ Jan Aushadhi Kendras across India with a valid medical prescription.",
        "official_website": "https://janaushadhi.gov.in"
    },
    {
        "id": 18,
        "scheme_name": "National Health Mission (NHM) Free Diagnostic & Drug Initiative",
        "category": "Health & Wellness",
        "beneficiary_group": "Public Healthcare Patients",
        "state": "All India (Central)",
        "description": "Ensures that all patients visiting public health facilities (PHCs, CHCs, District Hospitals) receive essential medicines and pathological diagnostics free of cost.",
        "benefits": "Free provision of essential generic medicines and diagnostic tests (blood, urine, X-ray, ECG) in government healthcare centres.",
        "eligibility_criteria": "All citizens receiving outpatient or inpatient treatment in public health institutions.",
        "application_procedure": "Directly accessible at government dispensaries, sub-district hospitals, and district healthcare centres.",
        "official_website": "https://nhm.gov.in"
    },
    {
        "id": 19,
        "scheme_name": "Pradhan Mantri Surakshit Matritva Abhiyan (PMSMA)",
        "category": "Health & Wellness",
        "beneficiary_group": "Pregnant Women",
        "state": "All India (Central)",
        "description": "Guarantees comprehensive and quality antenatal care (ANC) services free of cost to all pregnant women on the 9th day of every month.",
        "benefits": "Free diagnostic tests, ultrasound screening, blood pressure monitoring, hemoglobin checks, and specialist gynecologist consultations.",
        "eligibility_criteria": "All pregnant women in their 2nd and 3rd trimesters attending public healthcare facilities.",
        "application_procedure": "Visit any government hospital, CHC, or PHC on the 9th of every month with pregnancy registration card (Mother and Child Protection Card).",
        "official_website": "https://pmsma.mohfw.gov.in"
    },
    {
        "id": 20,
        "scheme_name": "Mission Indradhanush (Universal Immunization)",
        "category": "Health & Wellness",
        "beneficiary_group": "Children under 2 years, Pregnant Women",
        "state": "All India (Central)",
        "description": "Intensive immunization drive to vaccinate all unvaccinated and partially vaccinated children and pregnant mothers against life-threatening preventable diseases.",
        "benefits": "Free immunization vaccines protecting against 12 diseases: Tuberculosis, Diphtheria, Pertussis, Tetanus, Polio, Hepatitis B, Measles, Rubella, and Meningitis.",
        "eligibility_criteria": "All children aged 0-2 years and pregnant women across India.",
        "application_procedure": "Administered free of cost at local Anganwadi centres, primary health centres, and scheduled mobile immunization camps.",
        "official_website": "https://www.nhp.gov.in/mission-indradhanush"
    },
    {
        "id": 21,
        "scheme_name": "National TB Elimination Programme (Ni-kshay Poshan Yojana)",
        "category": "Health & Wellness",
        "beneficiary_group": "Tuberculosis (TB) Patients",
        "state": "All India (Central)",
        "description": "Provides nutritional support and direct cash assistance to all notified tuberculosis patients throughout their medical treatment course.",
        "benefits": "Financial benefit of Rs 500 per month deposited directly into patient's bank account for nutritional supplements until declared cured.",
        "eligibility_criteria": "All active TB patients notified and registered on the Ni-kshay web portal.",
        "application_procedure": "Automatic enrollment through government and registered private clinics upon diagnosis and entry on nikshay.in.",
        "official_website": "https://nikshay.in"
    },
    {
        "id": 22,
        "scheme_name": "Pradhan Mantri National Dialysis Programme (PMNDP)",
        "category": "Health & Wellness",
        "beneficiary_group": "Patients with End-Stage Renal Disease, Kidney Patients",
        "state": "All India (Central)",
        "description": "Provides free or highly subsidized hemodialysis and peritoneal dialysis treatment at district hospital facilities across India.",
        "benefits": "100% free hemodialysis sessions for Below Poverty Line (BPL) families; highly subsidized low cost for non-BPL patients.",
        "eligibility_criteria": "Patients suffering from chronic renal failure diagnosed by a nephrologist / medical officer.",
        "application_procedure": "Register at the dialysis unit of the nearest empaneled district civil hospital with BPL / Aadhaar proof.",
        "official_website": "https://nhm.gov.in/index1.php?lang=1&level=2&sublinkid=1063&lid=394"
    },
    {
        "id": 23,
        "scheme_name": "Swasthya Sathi Scheme",
        "category": "Health & Wellness",
        "beneficiary_group": "All Resident Families, Women Family Heads",
        "state": "West Bengal",
        "description": "Universal health insurance scheme of West Bengal providing smart-card based cashless secondary and tertiary hospitalization cover.",
        "benefits": "Cashless hospitalization coverage of Rs 5 Lakh per family per year, issued in the name of the eldest female member of the family.",
        "eligibility_criteria": "All permanent resident families of West Bengal without exclusions for pre-existing diseases.",
        "application_procedure": "Apply during 'Duare Sarkar' camps or online at swasthyasathi.gov.in with digital ration card and Aadhaar.",
        "official_website": "https://swasthyasathi.gov.in"
    },
    {
        "id": 24,
        "scheme_name": "Dr. YSR Aarogyasri Health Scheme",
        "category": "Health & Wellness",
        "beneficiary_group": "Low & Middle Income Families",
        "state": "Andhra Pradesh",
        "description": "Comprehensive cashless medical treatment coverage for BPL and low-income households in Andhra Pradesh for identified secondary and tertiary illnesses.",
        "benefits": "Free cashless treatment up to Rs 5 Lakh per family per year across 3,255 medical procedures in government and private network hospitals.",
        "eligibility_criteria": "Families having BPL ration card or annual family income below Rs 5 Lakh in Andhra Pradesh.",
        "application_procedure": "Present Aarogyasri card or Rice Card at Aarogya Mithra desk in any network hospital.",
        "official_website": "https://aarogyasri.ap.gov.in"
    },
    {
        "id": 25,
        "scheme_name": "Mahatma Jyotiba Phule Jan Arogya Yojana (MJPJAY)",
        "category": "Health & Wellness",
        "beneficiary_group": "Vulnerable & Poor Families of Maharashtra",
        "state": "Maharashtra",
        "description": "Cashless health insurance scheme for low-income families in Maharashtra covering critical illnesses, surgeries, and specialized therapies.",
        "benefits": "Cashless coverage up to Rs 5 Lakh per family per year for 1,356 medical procedures including heart surgery, cancer treatment, and neurosurgery.",
        "eligibility_criteria": "Families holding Yellow, Orange, or Antyodaya ration cards in Maharashtra.",
        "application_procedure": "Present ration card, Aadhaar, and photo ID at the Arogyamitra kiosk at empaneled hospitals.",
        "official_website": "https://www.jeevandayee.gov.in"
    },
    {
        "id": 26,
        "scheme_name": "Chief Minister Comprehensive Health Insurance Scheme (CMCHIS)",
        "category": "Health & Wellness",
        "beneficiary_group": "Low-Income Families of Tamil Nadu",
        "state": "Tamil Nadu",
        "description": "Cashless hospitalization scheme of Tamil Nadu providing high-standard medical treatment and specialized diagnostic procedures.",
        "benefits": "Medical cover up to Rs 5 Lakh per family per year for 1,513 procedures, including organ transplants and diagnostic packages.",
        "eligibility_criteria": "Families residing in Tamil Nadu with an annual family income of less than Rs 1,20,000 per annum.",
        "application_procedure": "Enroll at District Collectorate kiosk with village revenue officer income certificate and family ration card.",
        "official_website": "https://www.cmchistn.com"
    },
    {
        "id": 27,
        "scheme_name": "Karunya Benevolent Fund Scheme",
        "category": "Health & Wellness",
        "beneficiary_group": "Poor Patients Suffering from Fatal Diseases",
        "state": "Kerala",
        "description": "Kerala government health welfare initiative funded by state lottery revenues to support poor patients afflicted with cancer, kidney, and cardiovascular diseases.",
        "benefits": "Financial grant up to Rs 2 Lakh (up to Rs 3 Lakh in exceptional cancer/organ failure cases) for expensive medications and hospital care.",
        "eligibility_criteria": "Resident families of Kerala with annual family income below Rs 3 Lakh, verified by revenue authorities.",
        "application_procedure": "Submit medical treatment estimates and income certificate to District Medical Officer (DMO).",
        "official_website": "https://karunya.kerala.gov.in"
    },
    {
        "id": 28,
        "scheme_name": "Janani Shishu Suraksha Karyakram (JSSK)",
        "category": "Health & Wellness",
        "beneficiary_group": "Pregnant Women and Sick Newborns",
        "state": "All India (Central)",
        "description": "Eliminates all out-of-pocket expenses for institutional deliveries and care of sick infants in government health institutions.",
        "benefits": "Completely free normal and cesarean delivery, free drugs, diagnostics, diet during hospital stay, and free ambulance transport from home to hospital and back.",
        "eligibility_criteria": "All pregnant women delivering at public health facilities, and sick infants up to 1 year of age.",
        "application_procedure": "Available automatically upon admission at all public healthcare centers and government district hospitals.",
        "official_website": "https://nhm.gov.in/index1.php?lang=1&level=2&sublinkid=841&lid=307"
    },
    {
        "id": 29,
        "scheme_name": "Rashtriya Bal Swasthya Karyakram (RBSK)",
        "category": "Health & Wellness",
        "beneficiary_group": "Children from Birth to 18 Years",
        "state": "All India (Central)",
        "description": "Early detection and early intervention programme for children to treat 4 Ds: Defects at birth, Diseases, Deficiencies, and Development delays including disabilities.",
        "benefits": "Free comprehensive screening and free specialized surgical interventions (e.g. cleft lip, congenital heart defects, clubfoot) at District Early Intervention Centres.",
        "eligibility_criteria": "All children aged 0 to 18 years enrolled in Anganwadis and government schools across India.",
        "application_procedure": "Conducted by mobile health teams visiting schools and Anganwadi centres twice a year.",
        "official_website": "https://rbsk.gov.in"
    },
    {
        "id": 30,
        "scheme_name": "Ayushman Bharat Digital Mission (ABDM)",
        "category": "Health & Wellness",
        "beneficiary_group": "All Citizens, Healthcare Providers",
        "state": "All India (Central)",
        "description": "Digital health ecosystem enabling citizens to create a 14-digit digital health ID (ABHA) to digitally store, share, and access lab reports, prescriptions, and medical history.",
        "benefits": "Free national digital health record account (ABHA Card) enabling paperless hospital check-in, telemedicine consultations, and unified medical records.",
        "eligibility_criteria": "All Indian citizens with Aadhaar card or mobile number.",
        "application_procedure": "Generate instantly on healthid.ndhm.gov.in or through the ABHA mobile app.",
        "official_website": "https://abdm.gov.in"
    },

    # =========================================================================
    # 3. EDUCATION & LEARNING (15 Schemes)
    # =========================================================================
    {
        "id": 31,
        "scheme_name": "Post-Matric Scholarship Scheme for SC Students",
        "category": "Education & Learning",
        "beneficiary_group": "Scheduled Caste (SC) College & Higher Education Students",
        "state": "All India (Central)",
        "description": "Financial assistance to Scheduled Caste students studying at post-matriculation or post-secondary stages to enable them to complete their higher education.",
        "benefits": "Full reimbursement of non-refundable compulsory course tuition fees, along with monthly academic maintenance allowance up to Rs 13,500 per year.",
        "eligibility_criteria": "Students belonging to Scheduled Caste with total family income not exceeding Rs 2,50,000 per annum.",
        "application_procedure": "Apply annually through National Scholarship Portal (scholarships.gov.in) with caste certificate, income proof, and marksheets.",
        "official_website": "https://scholarships.gov.in"
    },
    {
        "id": 32,
        "scheme_name": "Central Sector Scheme of Scholarship for College and University Students",
        "category": "Education & Learning",
        "beneficiary_group": "Meritorious College and University Students",
        "state": "All India (Central)",
        "description": "Financial support to meritorious students from low-income families to meet day-to-day expenses while pursuing higher graduate and postgraduate studies.",
        "benefits": "Rs 12,000 per annum at graduation level for the first three years, and Rs 20,000 per annum at post-graduation level directly transferred via DBT.",
        "eligibility_criteria": "Students scoring above 80th percentile in Class 12 board exams, enrolled in regular degree courses, with annual family income below Rs 4.5 Lakh.",
        "application_procedure": "Apply on the National Scholarship Portal (NSP) during admission session.",
        "official_website": "https://scholarships.gov.in"
    },
    {
        "id": 33,
        "scheme_name": "National Means-cum-Merit Scholarship Scheme (NMMSS)",
        "category": "Education & Learning",
        "beneficiary_group": "Meritorious School Students of Class 9 to 12",
        "state": "All India (Central)",
        "description": "Incentivizes meritorious students from economically weaker sections to arrest dropouts at class 8 and encourage them to continue secondary schooling.",
        "benefits": "Scholarship grant of Rs 12,000 per annum (Rs 1,000 per month) from Class 9 to Class 12 paid through SBI direct bank transfer.",
        "eligibility_criteria": "Students studying in government / aided schools having scored at least 55% in Class 7, with annual parental income below Rs 3,50,000.",
        "application_procedure": "Appear for state-level NMMSS selection exam in Class 8 and register on National Scholarship Portal.",
        "official_website": "https://scholarships.gov.in"
    },
    {
        "id": 34,
        "scheme_name": "Pragati Scholarship Scheme for Girl Students",
        "category": "Education & Learning",
        "beneficiary_group": "Girl Students Pursuing Technical Degree / Diploma",
        "state": "All India (Central)",
        "description": "AICTE flagship initiative to empower girl students by providing financial assistance to advance technical and engineering education.",
        "benefits": "Scholarship amount of Rs 50,000 per annum for every year of technical degree or diploma course towards tuition fees, laptop, and books.",
        "eligibility_criteria": "Girl students admitted to AICTE-approved degree or diploma institutions, with family income not exceeding Rs 8 Lakh per annum.",
        "application_procedure": "Apply on National Scholarship Portal (NSP) with institute verification and AICTE enrollment details.",
        "official_website": "https://www.aicte-india.org/schemes/students-development-schemes/Pragati"
    },
    {
        "id": 35,
        "scheme_name": "Saksham Scholarship Scheme for Differently Abled Students",
        "category": "Education & Learning",
        "beneficiary_group": "Differently Abled (Divyangjan) Technical Students",
        "state": "All India (Central)",
        "description": "AICTE scheme to support specially-abled students to achieve technical education by removing financial constraints.",
        "benefits": "Rs 50,000 per annum for every year of technical study towards tuition fees and purchase of assistive software/hardware devices.",
        "eligibility_criteria": "Students with disability of not less than 40%, admitted to first year of degree/diploma course, with family income below Rs 8 Lakh.",
        "application_procedure": "Register through National Scholarship Portal with UDID disability certificate and college fee receipt.",
        "official_website": "https://www.aicte-india.org"
    },
    {
        "id": 36,
        "scheme_name": "Ishan Uday Special Scholarship for North Eastern Region",
        "category": "Education & Learning",
        "beneficiary_group": "Undergraduate Students from North East India",
        "state": "North Eastern States",
        "description": "UGC special scholarship scheme to improve gross enrollment ratio and promote higher education opportunities for youth of North Eastern states.",
        "benefits": "Rs 5,400 per month for general degree courses and Rs 7,800 per month for technical, medical, and professional degree courses.",
        "eligibility_criteria": "Students with domicile of North Eastern Region who passed Class 12 and got admitted to recognized colleges, family income below Rs 4.5 Lakh.",
        "application_procedure": "Apply on National Scholarship Portal with domicile certificate and university enrollment card.",
        "official_website": "https://scholarships.gov.in"
    },
    {
        "id": 37,
        "scheme_name": "PM POSHAN Scheme (Mid-Day Meal)",
        "category": "Education & Learning",
        "beneficiary_group": "School Children of Class 1 to 8",
        "state": "All India (Central)",
        "description": "Supplies free hot-cooked nutritious meals to school children in government and government-aided schools to enhance enrollment, retention, and nutrition.",
        "benefits": "Free daily nutritious meal providing 450 calories and 12g protein for primary classes, and 700 calories and 20g protein for upper primary classes.",
        "eligibility_criteria": "All children enrolled in government, local body, and government-aided primary and upper primary schools.",
        "application_procedure": "Automatically provided to all enrolled students during regular school hours.",
        "official_website": "https://pmposhan.education.gov.in"
    },
    {
        "id": 38,
        "scheme_name": "Kanyashree Prakalpa",
        "category": "Education & Learning",
        "beneficiary_group": "Adolescent Girls in Secondary & Higher Secondary Schools",
        "state": "West Bengal",
        "description": "UN Public Service award-winning conditional cash transfer scheme aimed at improving the status and education of girls while preventing early child marriage.",
        "benefits": "Annual scholarship of Rs 1,000 (K1) for girls aged 13-18 in school, and a one-time grant of Rs 25,000 (K2) upon turning 18 if unmarried and studying.",
        "eligibility_criteria": "Girl students of West Bengal aged 13 to 19 enrolled in recognized schools, madrasahs, or colleges, unmarried up to age 18.",
        "application_procedure": "Forms distributed and collected through schools and colleges, uploaded on kanyashree.gov.in.",
        "official_website": "https://wbkanyashree.gov.in"
    },
    {
        "id": 39,
        "scheme_name": "Free Laptop Distribution Scheme (Tamil Nadu)",
        "category": "Education & Learning",
        "beneficiary_group": "Higher Secondary & Polytechnic / Arts / Science College Students",
        "state": "Tamil Nadu",
        "description": "Empowers students with modern digital skills and IT equipment by providing free high-configuration laptops to government school and college students.",
        "benefits": "Free laptop loaded with operating system, educational software, and digital learning modules.",
        "eligibility_criteria": "Students passing Class 12 from government and government-aided schools in Tamil Nadu or pursuing recognized diplomas/degrees.",
        "application_procedure": "Distributed directly by the School Education and Higher Education Departments via educational institutions.",
        "official_website": "https://tnschools.gov.in"
    },
    {
        "id": 40,
        "scheme_name": "Mukhyamantri Medhavi Chhatra Yojana (MMVY)",
        "category": "Education & Learning",
        "beneficiary_group": "Meritorious Students of Madhya Pradesh",
        "state": "Madhya Pradesh",
        "description": "Ensures that financial constraints do not prevent meritorious students from pursuing higher education in premier medical, engineering, and law institutions.",
        "benefits": "Full tuition fee reimbursement for government and private colleges (IITs, NITs, IIMs, medical colleges, national law universities).",
        "eligibility_criteria": "Domicile of MP, scoring 70%+ in MP Board or 85%+ in CBSE Class 12, with annual parental income below Rs 6 Lakh.",
        "application_procedure": "Apply on the MP Scholarship Portal (scholarshipportal.mp.nic.in) with admission proof.",
        "official_website": "http://scholarshipportal.mp.nic.in/MedhaviChhatra/Default.aspx"
    },
    {
        "id": 41,
        "scheme_name": "Swami Vivekananda Merit-cum-Means Scholarship (SVMCM)",
        "category": "Education & Learning",
        "beneficiary_group": "Meritorious & Economically Backward Students of West Bengal",
        "state": "West Bengal",
        "description": "Assists meritorious students belonging to economically backward classes in West Bengal to pursue higher secondary, undergraduate, and postgraduate studies.",
        "benefits": "Monthly stipend ranging from Rs 1,000 to Rs 5,000 per month depending on degree level (engineering, medical, general degree).",
        "eligibility_criteria": "Resident of West Bengal with at least 60% marks in qualifying exams and annual family income not exceeding Rs 2,50,000.",
        "application_procedure": "Online application via svmcm.wbhed.gov.in with income certificate and institute admission fee slip.",
        "official_website": "https://svmcm.wbhed.gov.in"
    },
    {
        "id": 42,
        "scheme_name": "Mukhyamantri Kanya Utthan Yojana",
        "category": "Education & Learning",
        "beneficiary_group": "Girl Students from Birth to Graduation",
        "state": "Bihar",
        "description": "Comprehensive incentive scheme from birth to graduation to promote female literacy, health, and empower women in Bihar.",
        "benefits": "Cumulative financial incentives up to Rs 54,100 from birth till degree completion, including Rs 25,000 upon passing Class 12 and Rs 50,000 upon graduation.",
        "eligibility_criteria": "Unmarried female students passing Class 12 from Bihar State Board, and female graduates from recognized Bihar universities.",
        "application_procedure": "Apply on the Medhasoft portal (medhasoft.bih.nic.in) with college registration number and bank account details.",
        "official_website": "http://medhasoft.bih.nic.in"
    },
    {
        "id": 43,
        "scheme_name": "Begum Hazrat Mahal National Scholarship",
        "category": "Education & Learning",
        "beneficiary_group": "Meritorious Minority Girl Students",
        "state": "All India (Central)",
        "description": "Scholarship for meritorious girl students belonging to economically weaker minority communities (Muslims, Christians, Sikhs, Buddhists, Jains, Parsis).",
        "benefits": "Rs 5,000 for Class 9 and 10; Rs 6,000 for Class 11 and 12 deposited directly into student's bank account.",
        "eligibility_criteria": "Girl students from notified minority communities scoring at least 50% marks in previous exam, family income below Rs 2 Lakh.",
        "application_procedure": "Apply online via the National Scholarship Portal (NSP).",
        "official_website": "https://scholarships.gov.in"
    },
    {
        "id": 44,
        "scheme_name": "Dr. Ambedkar Post-Matric Scholarship for EBC Students",
        "category": "Education & Learning",
        "beneficiary_group": "Economically Backward Class (EBC) College Students",
        "state": "All India (Central)",
        "description": "Centrally sponsored scheme providing financial assistance to Economically Backward Class students studying at post-secondary stage.",
        "benefits": "Reimbursement of compulsory course fees and monthly study maintenance allowance for college students.",
        "eligibility_criteria": "General category candidates belonging to Economically Backward Classes with annual parental income not exceeding Rs 2,50,000.",
        "application_procedure": "Apply through the National Scholarship Portal with income certificate and college admission receipt.",
        "official_website": "https://scholarships.gov.in"
    },
    {
        "id": 45,
        "scheme_name": "National Fellowship for OBC Students",
        "category": "Education & Learning",
        "beneficiary_group": "OBC Students Pursuing M.Phil and Ph.D.",
        "state": "All India (Central)",
        "description": "Provides financial assistance to Other Backward Class (OBC) research scholars pursuing regular full-time advanced degrees in sciences, humanities, and engineering.",
        "benefits": "Junior Research Fellowship (JRF) of Rs 31,000 per month and Senior Research Fellowship (SRF) of Rs 35,000 per month, plus contingency grant and HRA.",
        "eligibility_criteria": "OBC candidates who have qualified UGC-NET / CSIR-NET and registered for full-time M.Phil / Ph.D. in recognized universities.",
        "application_procedure": "Apply online through the designated UGC or Ministry of Social Justice fellowship portal.",
        "official_website": "https://ugc.gov.in"
    },

    # =========================================================================
    # 4. HOUSING & SHELTER (10 Schemes)
    # =========================================================================
    {
        "id": 46,
        "scheme_name": "Pradhan Mantri Awas Yojana - Urban (PMAY-U)",
        "category": "Housing & Shelter",
        "beneficiary_group": "Urban Poor, EWS, LIG, Slum Dwellers",
        "state": "All India (Central)",
        "description": "Housing for All mission in urban areas providing pucca houses with basic civic amenities (water, sanitation, electricity) to eligible urban families.",
        "benefits": "Central grant of Rs 1.5 Lakh to Rs 2.67 Lakh as upfront interest subsidy on home loans under Credit Linked Subsidy Scheme (CLSS) or direct construction grant.",
        "eligibility_criteria": "Beneficiary family must not own a pucca house anywhere in India. Family income caps: EWS (up to Rs 3 Lakh), LIG (Rs 3-6 Lakh). Female head ownership mandatory.",
        "application_procedure": "Apply online at pmaymis.gov.in or nearest Common Service Centre (CSC) with Aadhaar and income certificate.",
        "official_website": "https://pmaymis.gov.in"
    },
    {
        "id": 47,
        "scheme_name": "Pradhan Mantri Awas Yojana - Gramin (PMAY-G)",
        "category": "Housing & Shelter",
        "beneficiary_group": "Homeless Rural Families, Families in Kuccha/Dilapidated Houses",
        "state": "All India (Central)",
        "description": "Provides financial assistance to rural poor households for constructing pucca houses with basic amenities like piped water, electricity, and clean cooking fuel.",
        "benefits": "Financial grant of Rs 1,20,000 in plains and Rs 1,30,000 in hilly/hilly/IAP states, plus Rs 12,000 for toilet construction and 90 days of MGNREGA wage labor.",
        "eligibility_criteria": "Identified through SECC 2011 and Awaas+ survey list approved by Gram Sabha. Families living in zero, one, or two-room kuccha houses.",
        "application_procedure": "Gram Panchayat verification based on Priority List; fund directly credited to bank account in 3 stages linked to geo-tagged photo verification.",
        "official_website": "https://pmayg.nic.in"
    },
    {
        "id": 48,
        "scheme_name": "Credit Linked Subsidy Scheme (CLSS) under PMAY",
        "category": "Housing & Shelter",
        "beneficiary_group": "Middle Income Groups (MIG-I and MIG-II), EWS, LIG",
        "state": "All India (Central)",
        "description": "Interest subsidy on home loans for acquisition, construction, or extension of houses for eligible middle and low income urban buyers.",
        "benefits": "Upfront interest subsidy of 3% to 6.5% on housing loans up to Rs 12 Lakh, reducing total loan EMI burden significantly.",
        "eligibility_criteria": "Households without a pucca house in India with annual household income up to Rs 18 Lakh.",
        "application_procedure": "Apply directly through primary lending institutions (banks, housing finance companies) while applying for a home loan.",
        "official_website": "https://pmayuclap.gov.in"
    },
    {
        "id": 49,
        "scheme_name": "Affordable Rental Housing Complexes (ARHCs)",
        "category": "Housing & Shelter",
        "beneficiary_group": "Urban Migrants, Construction Workers, Industrial Labourers",
        "state": "All India (Central)",
        "description": "Provides affordable, clean, and dignified rental housing close to workplaces for urban migrants and industrial workers.",
        "benefits": "Concessional low monthly rental accommodation with piped water, sewage, electricity, and security.",
        "eligibility_criteria": "Urban migrants, street vendors, rickshaw pullers, factory laborers, and industrial workers without urban homes.",
        "application_procedure": "Managed through urban local bodies (ULBs) and industrial concessionaires.",
        "official_website": "https://arhc.mohua.gov.in"
    },
    {
        "id": 50,
        "scheme_name": "Biju Pucca Ghar Yojana (BPGY)",
        "category": "Housing & Shelter",
        "beneficiary_group": "Rural Poor Families of Odisha",
        "state": "Odisha",
        "description": "Flagship housing scheme of Odisha ensuring all kuccha houses in rural areas are converted into durable pucca houses.",
        "benefits": "Rs 1,20,000 for plain areas and Rs 1,30,000 for hard/naxal-affected areas disbursed directly in 4 installments based on construction stages.",
        "eligibility_criteria": "Rural households residing in kuccha houses in Odisha, verified by Panchayati Raj department.",
        "application_procedure": "Selection by Gram Panchayat and verification through the Odisha Rural Housing portal.",
        "official_website": "https://rhodisha.gov.in"
    },
    {
        "id": 51,
        "scheme_name": "Basava Vasati Yojana",
        "category": "Housing & Shelter",
        "beneficiary_group": "Economically Weaker Section (EWS) of Karnataka",
        "state": "Karnataka",
        "description": "Karnataka government scheme aimed at providing affordable pucca housing to homeless and kuccha house dwellers in rural areas.",
        "benefits": "Financial assistance of Rs 1,50,000 for house construction and building materials subsidy.",
        "eligibility_criteria": "Permanent residents of Karnataka below poverty line or low income group, having no other pucca house in their name.",
        "application_procedure": "Apply via Rajiv Gandhi Housing Corporation Limited (RGHCL) portal (ashraya.karnataka.gov.in).",
        "official_website": "https://ashraya.karnataka.gov.in"
    },
    {
        "id": 52,
        "scheme_name": "Deendayal Antyodaya Yojana - Shelter for Urban Homeless (SUH)",
        "category": "Housing & Shelter",
        "beneficiary_group": "Urban Homeless, Destitute, Runaway Persons",
        "state": "All India (Central)",
        "description": "Ensures availability of permanent 24/7 all-weather shelters equipped with essential services (beds, drinking water, toilets) for the urban homeless.",
        "benefits": "Free shelter stay, clean drinking water, sanitation facilities, security, recreation, and link to social security pensions.",
        "eligibility_criteria": "Any homeless or destitute person found living on pavements, roadside, railway stations, or bus terminals in urban areas.",
        "application_procedure": "Direct walk-in access to any city municipal homeless shelter across India.",
        "official_website": "https://nulm.gov.in"
    },
    {
        "id": 53,
        "scheme_name": "DDA Housing Scheme",
        "category": "Housing & Shelter",
        "beneficiary_group": "Citizens Seeking Affordable Flats in National Capital",
        "state": "Delhi",
        "description": "Delhi Development Authority scheme providing subsidized ready-to-move-in flats under EWS, LIG, MIG, and HIG categories.",
        "benefits": "Allotment of well-constructed apartments in prime Delhi localities at concessional, regulated prices via transparent computerized draw.",
        "eligibility_criteria": "Indian citizen aged 18+ who does not own any freehold or leasehold residential plot or flat in Delhi exceeding 67 sq meters.",
        "application_procedure": "Online application and registration on the DDA housing portal (eservices.dda.org.in).",
        "official_website": "https://dda.gov.in"
    },
    {
        "id": 54,
        "scheme_name": "Mukhya Mantri Gramin Awas Yojana",
        "category": "Housing & Shelter",
        "beneficiary_group": "Disaster-affected or Flood-affected Rural Families",
        "state": "Uttar Pradesh",
        "description": "Provides financial support for house construction to rural families in UP affected by natural calamities, leprosy patients, and marginalized forest dwellers.",
        "benefits": "Financial grant of Rs 1,20,000 to Rs 1,30,000 credited directly into the bank accounts of beneficiaries.",
        "eligibility_criteria": "Homeless families of UP excluded from PMAY-G list but affected by floods, epidemics, or extreme poverty.",
        "application_procedure": "Identification through Block Development Officer (BDO) and district magistrate survey.",
        "official_website": "http://mmgay.up.gov.in"
    },
    {
        "id": 55,
        "scheme_name": "NTR Housing Scheme (YSR Housing)",
        "category": "Housing & Shelter",
        "beneficiary_group": "Homeless Poor of Andhra Pradesh",
        "state": "Andhra Pradesh",
        "description": "Provides completely free house sites (Navaratnalu Pedalandariki Illu) and financial aid to construct pucca houses for low-income families.",
        "benefits": "Free registration of house site in the name of the female head and Rs 1,80,000 direct financial grant for house construction.",
        "eligibility_criteria": "BPL card holders and homeless resident families of Andhra Pradesh.",
        "application_procedure": "Apply through Gram/Ward Sachivalayam with White Ration Card and Aadhaar card.",
        "official_website": "https://housing.ap.gov.in"
    },

    # =========================================================================
    # 5. WOMEN & CHILD WELFARE (10 Schemes)
    # =========================================================================
    {
        "id": 56,
        "scheme_name": "Sukanya Samriddhi Yojana (SSY)",
        "category": "Women & Child Welfare",
        "beneficiary_group": "Girl Child (up to 10 years of age), Parents",
        "state": "All India (Central)",
        "description": "Small deposit savings scheme for girl children backed by the Government of India, designed to build a dedicated education and marriage fund.",
        "benefits": "High compound interest rate (8.2% p.a.), complete triple-tax exemption under Section 80C (EEE status), and partial withdrawal for higher education.",
        "eligibility_criteria": "Account opened by legal parents/guardians for a girl child from her birth up to the age of 10 years. Maximum two accounts per family.",
        "application_procedure": "Open account at any post office or authorized commercial bank with girl's birth certificate and parent's KYC documents.",
        "official_website": "https://www.indiapost.gov.in"
    },
    {
        "id": 57,
        "scheme_name": "Pradhan Mantri Matru Vandana Yojana (PMMVY)",
        "category": "Women & Child Welfare",
        "beneficiary_group": "Pregnant Women and Lactating Mothers",
        "state": "All India (Central)",
        "description": "Maternity benefit cash incentive scheme providing partial wage compensation to promote health-seeking behavior and nutrition among pregnant women.",
        "benefits": "Direct cash transfer of Rs 5,000 for first child in two installments upon early pregnancy registration and institutional birth; Rs 6,000 for second girl child.",
        "eligibility_criteria": "Pregnant and lactating mothers who are not regular employees of Central/State Government or PSUs.",
        "application_procedure": "Enroll at nearest Anganwadi Centre or through PMMVY Citizen Portal (pmmvy.nic.in) with MCP Card and Aadhaar.",
        "official_website": "https://pmmvy.nic.in"
    },
    {
        "id": 58,
        "scheme_name": "Beti Bachao Beti Padhao (BBBP)",
        "category": "Women & Child Welfare",
        "beneficiary_group": "Girls, Families, Community",
        "state": "All India (Central)",
        "description": "National multi-sectoral campaign targeting sex selective abortion, ensuring survival, protection, and education of the girl child.",
        "benefits": "Community sensitization, school infrastructure upgrades for girls, strict enforcement of PC-PNDT Act, and access to girls education stipends.",
        "eligibility_criteria": "All girl children across all districts of India.",
        "application_procedure": "Implemented through coordinated awareness programmes by Women & Child, Health, and Education ministries.",
        "official_website": "https://wcd.nic.in/bbbp-schemes"
    },
    {
        "id": 59,
        "scheme_name": "Poshan Abhiyaan (National Nutrition Mission)",
        "category": "Women & Child Welfare",
        "beneficiary_group": "Children (0-6 years), Pregnant Women, Lactating Mothers",
        "state": "All India (Central)",
        "description": "Multi-ministerial convergence mission aimed at reducing stunting, undernutrition, anemia, and low birth weight in children and mothers.",
        "benefits": "Free supplementary nutrition through Anganwadi centres, growth monitoring, fortified rations, and nutrition counseling.",
        "eligibility_criteria": "All children aged 0-6 years, pregnant women, and nursing mothers registered with local Anganwadi centres.",
        "application_procedure": "Register at the nearest local Anganwadi centre in your village or ward.",
        "official_website": "https://poshanabhiyaan.gov.in"
    },
    {
        "id": 60,
        "scheme_name": "One Stop Centre Scheme (Sakhi)",
        "category": "Women & Child Welfare",
        "beneficiary_group": "Women Affected by Violence, Distress",
        "state": "All India (Central)",
        "description": "Supports women affected by domestic or public violence under one roof with medical aid, police assistance, legal counseling, and psycho-social support.",
        "benefits": "Immediate 24-hour emergency medical care, temporary shelter up to 5 days, free legal aid, counseling, and video conferencing with courts.",
        "eligibility_criteria": "Any woman or girl facing violence, abuse, harassment, or emotional trauma.",
        "application_procedure": "Walk into the Sakhi Centre at the district hospital or call Women Helpline 181.",
        "official_website": "https://wcd.nic.in/schemes/one-stop-centre-scheme-1"
    },
    {
        "id": 61,
        "scheme_name": "Ladli Laxmi Yojana",
        "category": "Women & Child Welfare",
        "beneficiary_group": "Girl Children Born in Madhya Pradesh",
        "state": "Madhya Pradesh",
        "description": "Pioneer welfare scheme of MP providing financial security to girls from birth to marriage, improving sex ratio and preventing child marriage.",
        "benefits": "Cumulative financial incentives of Rs 1,43,000 paid at educational milestones (Class 6, 9, 11, college admission) and final lump sum at age 21.",
        "eligibility_criteria": "Girl child born in MP whose parents are permanent residents and non-income tax payers.",
        "application_procedure": "Register within one year of birth at Anganwadi or online at ladlilaxmi.mp.gov.in.",
        "official_website": "https://ladlilaxmi.mp.gov.in"
    },
    {
        "id": 62,
        "scheme_name": "Working Women Hostel Scheme",
        "category": "Women & Child Welfare",
        "beneficiary_group": "Employed Women Staying Away from Home",
        "state": "All India (Central)",
        "description": "Provides safe, hygienic, and affordable hostel accommodation with day care facilities (crèche) for working women living away from their families.",
        "benefits": "Subsidized, secure hostel living with meal facilities, round-the-clock security, Wi-Fi, and nursery daycare for children up to 5 years.",
        "eligibility_criteria": "Working women whose monthly gross income does not exceed Rs 50,000 (metropolitan) or Rs 35,000 (other areas).",
        "application_procedure": "Apply directly to the management of government-supported Working Women Hostels in the respective city.",
        "official_website": "https://wcd.nic.in"
    },
    {
        "id": 63,
        "scheme_name": "Kanya Sumangala Yojana",
        "category": "Women & Child Welfare",
        "beneficiary_group": "Girl Children of Uttar Pradesh",
        "state": "Uttar Pradesh",
        "description": "Financial assistance program by UP government providing monetary grants at various stages of a girl child's health and educational milestones.",
        "benefits": "Total cash assistance of Rs 25,000 disbursed across 6 stages from birth, complete vaccination, school admission, to degree/diploma entry.",
        "eligibility_criteria": "Permanent resident of UP with annual family income below Rs 3 Lakh. Maximum two girls per family.",
        "application_procedure": "Online application via mksy.up.gov.in with birth certificate, vaccination card, and school admission receipt.",
        "official_website": "https://mksy.up.gov.in"
    },
    {
        "id": 64,
        "scheme_name": "Bhagyalakshmi Scheme",
        "category": "Women & Child Welfare",
        "beneficiary_group": "Girl Children Born in BPL Families of Karnataka",
        "state": "Karnataka",
        "description": "Promotes the birth of girl children in below poverty line families of Karnataka, providing health insurance and education savings bond.",
        "benefits": "Health insurance cover up to Rs 25,000 per year, annual scholarships, and maturity payment of Rs 1 Lakh on completing 18 years of age.",
        "eligibility_criteria": "Girls born in BPL families of Karnataka, registered within one year of birth. Maximum two girls per family.",
        "application_procedure": "Enroll through Child Development Project Officer (CDPO) or local Anganwadi worker.",
        "official_website": "https://blakshmi.kar.nic.in"
    },
    {
        "id": 65,
        "scheme_name": "Mission Vatsalya (Child Protection Services)",
        "category": "Women & Child Welfare",
        "beneficiary_group": "Children in Difficult Circumstances, Orphans, Runaway Children",
        "state": "All India (Central)",
        "description": "National framework for child protection and child welfare services supporting orphaned, abandoned, and distressed children.",
        "benefits": "Non-institutional care sponsorship of Rs 4,000 per month per child for foster care or family-based rehabilitation, shelter homes, and education.",
        "eligibility_criteria": "Children under 18 years who are orphans, children of single mothers, or child victims of violence.",
        "application_procedure": "Assistance coordinated through District Child Protection Unit (DCPU) and Child Welfare Committees (CWCs).",
        "official_website": "https://wcd.nic.in"
    },

    # =========================================================================
    # 6. SOCIAL WELFARE & PENSIONS (10 Schemes)
    # =========================================================================
    {
        "id": 66,
        "scheme_name": "Indira Gandhi National Old Age Pension Scheme (IGNOAPS)",
        "category": "Social Welfare & Pensions",
        "beneficiary_group": "Elderly Senior Citizens, BPL Citizens",
        "state": "All India (Central)",
        "description": "Non-contributory monthly pension provided to senior citizens living below the poverty line to ensure dignified social security in old age.",
        "benefits": "Monthly pension of Rs 200 (for age 60-79) and Rs 500 (for age 80+), supplemented by state matching grants up to Rs 1,000 to Rs 2,500 per month.",
        "eligibility_criteria": "Indian citizens aged 60 years and above belonging to a household categorized as Below Poverty Line (BPL).",
        "application_procedure": "Submit application to Gram Panchayat or Block Development Officer with age and BPL proof.",
        "official_website": "https://nsap.nic.in"
    },
    {
        "id": 67,
        "scheme_name": "Indira Gandhi National Widow Pension Scheme (IGNWPS)",
        "category": "Social Welfare & Pensions",
        "beneficiary_group": "Widows, Destitute Women",
        "state": "All India (Central)",
        "description": "Monthly pension support to widows living below the poverty line to support their livelihood and family sustenance.",
        "benefits": "Monthly financial pension of Rs 300 to Rs 1,500 directly transferred into the beneficiary's bank account (with state additions).",
        "eligibility_criteria": "Widows aged between 40 and 79 years belonging to a Below Poverty Line (BPL) family.",
        "application_procedure": "Apply at the local municipal corporation office or block office with husband's death certificate and BPL ration card.",
        "official_website": "https://nsap.nic.in"
    },
    {
        "id": 68,
        "scheme_name": "Indira Gandhi National Disability Pension Scheme (IGNDPS)",
        "category": "Social Welfare & Pensions",
        "beneficiary_group": "Persons with Severe / Multiple Disabilities",
        "state": "All India (Central)",
        "description": "Social security monthly pension for severely disabled individuals living below poverty line to assist in medical and daily living expenses.",
        "benefits": "Monthly pension of Rs 300 to Rs 2,000 per month (combined central and state contribution) paid directly via DBT.",
        "eligibility_criteria": "Persons aged 18 years and above with severe disability of 80% or multiple disabilities, belonging to BPL households.",
        "application_procedure": "Apply to the Social Welfare Department with UDID (Unique Disability ID) card and BPL card.",
        "official_website": "https://nsap.nic.in"
    },
    {
        "id": 69,
        "scheme_name": "Atal Pension Yojana (APY)",
        "category": "Social Welfare & Pensions",
        "beneficiary_group": "Unorganized Sector Workers, Self-Employed Citizens",
        "state": "All India (Central)",
        "description": "Government-backed guaranteed minimum pension scheme for workers in the unorganized sector to create social security for retirement.",
        "benefits": "Guaranteed minimum monthly pension of Rs 1,000, Rs 2,000, Rs 3,000, Rs 4,000, or Rs 5,000 after reaching 60 years of age, based on small monthly contributions.",
        "eligibility_criteria": "Indian citizens aged 18 to 40 years holding a savings bank account. (Non-taxpayers).",
        "application_procedure": "Enroll through any public or private commercial bank, post office, or net-banking with auto-debit consent.",
        "official_website": "https://www.npscra.nsdl.co.in"
    },
    {
        "id": 70,
        "scheme_name": "Pradhan Mantri Vaya Vandana Yojana (PMVVY)",
        "category": "Social Welfare & Pensions",
        "beneficiary_group": "Senior Citizens aged 60+",
        "state": "All India (Central)",
        "description": "Retirement and pension scheme for senior citizens operated by LIC, offering guaranteed interest rate returns against market volatility.",
        "benefits": "Assured regular pension return of 7.4% per annum payable monthly, quarterly, or annually for a 10-year policy period on investment up to Rs 15 Lakh.",
        "eligibility_criteria": "Senior citizens aged 60 years and above.",
        "application_procedure": "Purchased online or offline exclusively through the Life Insurance Corporation of India (LIC).",
        "official_website": "https://licindia.in"
    },
    {
        "id": 71,
        "scheme_name": "Rashtriya Vayoshri Yojana (RVY)",
        "category": "Social Welfare & Pensions",
        "beneficiary_group": "Senior Citizens with Age-Related Disabilities",
        "state": "All India (Central)",
        "description": "Provides physical aids and assisted-living devices for senior citizens belonging to BPL category suffering from age-related physical infirmities.",
        "benefits": "Free distribution of walking sticks, elbow crutches, walkers, tripods, hearing aids, wheelchairs, artificial dentures, and spectacles.",
        "eligibility_criteria": "Senior citizens aged 60+ belonging to BPL category certified by registered medical officers.",
        "application_procedure": "Assessed at screening camps organized by ALIMCO (Artificial Limbs Manufacturing Corporation) and district administrations.",
        "official_website": "https://socialjustice.gov.in"
    },
    {
        "id": 72,
        "scheme_name": "ADIP Scheme (Assistance to Disabled Persons)",
        "category": "Social Welfare & Pensions",
        "beneficiary_group": "Differently Abled Persons (Divyangjan)",
        "state": "All India (Central)",
        "description": "Assists needy disabled persons in procuring sophisticated, scientifically manufactured modern standard aids and prosthetic appliances.",
        "benefits": "100% free aids and appliances (prosthetics, motorized tricycles, braille kits, cochlear implants) for income up to Rs 20,000 per month.",
        "eligibility_criteria": "Indian citizen with 40%+ certified disability and monthly income not exceeding Rs 30,000 (50% subsidy for Rs 20,000-30,000 slab).",
        "application_procedure": "Apply online at adip.depwd.gov.in or attend ALIMCO camp with disability certificate.",
        "official_website": "https://adip.depwd.gov.in"
    },
    {
        "id": 73,
        "scheme_name": "National Family Benefit Scheme (NFBS)",
        "category": "Social Welfare & Pensions",
        "beneficiary_group": "BPL Families Losing Primary Breadwinner",
        "state": "All India (Central)",
        "description": "Emergency one-time financial safety net provided to Below Poverty Line households upon the death of the primary breadwinner of the family.",
        "benefits": "One-time lump sum grant of Rs 20,000 deposited into the surviving bank account of the head of the bereaved family.",
        "eligibility_criteria": "Primary male or female breadwinner aged between 18 and 59 years died, and family lives below poverty line.",
        "application_procedure": "Apply within one year of death at the Block Development Office or Municipal office with death certificate and BPL card.",
        "official_website": "https://nsap.nic.in"
    },
    {
        "id": 74,
        "scheme_name": "Sanjay Gandhi Niradhar Anudan Yojana",
        "category": "Social Welfare & Pensions",
        "beneficiary_group": "Destitute Persons, Widows, Transgender, Severe Patients",
        "state": "Maharashtra",
        "description": "Maharashtra government welfare assistance scheme providing monthly maintenance support to destitute persons, blind, cancer, and leprosy patients.",
        "benefits": "Financial aid of Rs 1,000 per month for a single person and Rs 1,200 per month for families with two or more beneficiaries.",
        "eligibility_criteria": "Destitute residents of Maharashtra having no source of livelihood and annual family income below Rs 21,000.",
        "application_procedure": "Submit form to the Tahsildar / Taluk office with medical and income proof.",
        "official_website": "https://sjsa.maharashtra.gov.in"
    },
    {
        "id": 75,
        "scheme_name": "Old Age Samman Allowance",
        "category": "Social Welfare & Pensions",
        "beneficiary_group": "Senior Citizens of Haryana",
        "state": "Haryana",
        "description": "State pension scheme of Haryana honoring and supporting elderly citizens with one of India's highest monthly social welfare stipends.",
        "benefits": "Monthly pension of Rs 3,000 per month directly deposited into the senior citizen's bank account.",
        "eligibility_criteria": "Residents of Haryana aged 60+ whose total combined family income from all sources does not exceed Rs 3 Lakh per year.",
        "application_procedure": "Automated verification through Parivar Pehchan Patra (PPP) portal or apply at Antyodaya Saral Kendra.",
        "official_website": "https://socialjusticehry.gov.in"
    },

    # =========================================================================
    # 7. EMPLOYMENT, SKILLS & LIVELIHOOD (10 Schemes)
    # =========================================================================
    {
        "id": 76,
        "scheme_name": "Mahatma Gandhi National Rural Employment Guarantee Scheme (MGNREGS)",
        "category": "Employment, Skills & Livelihood",
        "beneficiary_group": "Rural Adult Households, Unskilled Workers",
        "state": "All India (Central)",
        "description": "Legal guarantee of at least 100 days of wage employment in every financial year to adult members of any rural household willing to do public manual work.",
        "benefits": "Guaranteed 100 days of wage employment at notified statutory daily wage rates, paid weekly directly into bank accounts. Unemployment allowance if work is not given within 15 days.",
        "eligibility_criteria": "Adult citizens aged 18+ residing in rural areas willing to undertake unskilled manual labor.",
        "application_procedure": "Apply for Job Card at local Gram Panchayat; work allocated on written demand within 15 days.",
        "official_website": "https://nrega.nic.in"
    },
    {
        "id": 77,
        "scheme_name": "Pradhan Mantri Kaushal Vikas Yojana (PMKVY 4.0)",
        "category": "Employment, Skills & Livelihood",
        "beneficiary_group": "Unemployed Youth, School/College Dropouts",
        "state": "All India (Central)",
        "description": "Skill certification scheme enabling Indian youth to take up industry-relevant skill training that helps them secure a better livelihood and jobs.",
        "benefits": "Completely free short-term vocational training, skill certification under National Skills Qualifications Framework (NSQF), assessment allowance, and placement assistance.",
        "eligibility_criteria": "Indian youth aged 15-45 looking for employment or wanting to get their prior skills certified (Recognition of Prior Learning - RPL).",
        "application_procedure": "Register on Skill India Digital portal (skillindiadigital.gov.in) and choose local training centre and trade.",
        "official_website": "https://www.pmkvyofficial.org"
    },
    {
        "id": 78,
        "scheme_name": "National Apprenticeship Promotion Scheme (NAPS)",
        "category": "Employment, Skills & Livelihood",
        "beneficiary_group": "ITI Passouts, Diploma Holders, Graduates, Youth",
        "state": "All India (Central)",
        "description": "Promotes apprenticeship training in establishments by reimbursing stipends directly to trainees and sharing basic training costs with employers.",
        "benefits": "Government pays 25% of prescribed stipend up to Rs 1,500 per month directly into apprentice's bank account, with the employer paying the remaining balance.",
        "eligibility_criteria": "Citizens aged 14+ having completed minimum educational qualification (5th/8th/10th/12th/ITI/Diploma/Degree) for designated trades.",
        "application_procedure": "Register profile on apprenticeshipindia.gov.in and apply for open company apprenticeship vacancies.",
        "official_website": "https://apprenticeshipindia.gov.in"
    },
    {
        "id": 79,
        "scheme_name": "PM SVANidhi (PM Street Vendor's AtmaNirbhar Nidhi)",
        "category": "Employment, Skills & Livelihood",
        "beneficiary_group": "Street Vendors, Hawkers, Micro Retailers",
        "state": "All India (Central)",
        "description": "Special micro-credit facility providing affordable collateral-free working capital loans to urban and peri-urban street vendors to resume livelihoods.",
        "benefits": "Collateral-free loan of Rs 10,000 (1st tranche), Rs 20,000 (2nd tranche), and Rs 50,000 (3rd tranche) with 7% interest subsidy on prompt repayment and monthly cashback on digital transactions.",
        "eligibility_criteria": "Street vendors possessing Certificate of Vending / ID card issued by Urban Local Bodies (ULBs).",
        "application_procedure": "Apply on pmsvanidhi.mohua.gov.in or through bank branches / Common Service Centres with Aadhaar.",
        "official_website": "https://pmsvanidhi.mohua.gov.in"
    },
    {
        "id": 80,
        "scheme_name": "Deen Dayal Upadhyaya Grameen Kaushalya Yojana (DDU-GKY)",
        "category": "Employment, Skills & Livelihood",
        "beneficiary_group": "Rural Poor Youth aged 15-35",
        "state": "All India (Central)",
        "description": "Placement-linked skill training program for rural poor youth, transforming rural youth into an economically independent globally relevant workforce.",
        "benefits": "Free residential/non-residential market-oriented skill training, uniform, books, computer lab access, and guaranteed placement with minimum 70% job guarantee.",
        "eligibility_criteria": "Rural youth aged 15 to 35 years belonging to poor rural households (BPL or MGNREGA worker families).",
        "application_procedure": "Register on kaushalpanjee.nic.in or enroll through Gram Panchayat mobilization camps.",
        "official_website": "https://ddugky.gov.in"
    },
    {
        "id": 81,
        "scheme_name": "Deendayal Antyodaya Yojana - National Rural Livelihoods Mission (DAY-NRLM)",
        "category": "Employment, Skills & Livelihood",
        "beneficiary_group": "Rural Women Self Help Groups (SHGs)",
        "state": "All India (Central)",
        "description": "Mobilizes rural poor women into Self Help Groups (SHGs) and provides revolving funds, community investment support, and bank linkages for micro-enterprises.",
        "benefits": "Revolving fund of Rs 15,000 and Community Investment Support Fund (CIF) up to Rs 1.5 Lakh per SHG, plus interest subvention for bank loans up to Rs 3 Lakh at 7%.",
        "eligibility_criteria": "Rural women from vulnerable households organized into affinity-based Self Help Groups.",
        "application_procedure": "Facilitated by Village Organizations and Block Mission Management Units of NRLM.",
        "official_website": "https://aajeevika.gov.in"
    },
    {
        "id": 82,
        "scheme_name": "Mukhyamantri Yuva Swarozgar Yojana (Uttar Pradesh)",
        "category": "Employment, Skills & Livelihood",
        "beneficiary_group": "Unemployed Youth of Uttar Pradesh",
        "state": "Uttar Pradesh",
        "description": "Promotes self-employment and micro-enterprise among educated unemployed youth of UP by providing subsidized bank loan financing.",
        "benefits": "Loans up to Rs 25 Lakh for manufacturing sector and up to Rs 10 Lakh for service sector, with 25% margin money capital subsidy from state government.",
        "eligibility_criteria": "Resident of UP aged 18 to 40 years, passed at least High School (Class 10), and not a defaulter in any bank.",
        "application_procedure": "Apply on the UP MSME single window portal (diupmsme.upsdc.gov.in).",
        "official_website": "https://diupmsme.upsdc.gov.in"
    },
    {
        "id": 83,
        "scheme_name": "Pradhan Mantri Rojgar Protsahan Yojana (PMRPY)",
        "category": "Employment, Skills & Livelihood",
        "beneficiary_group": "New Formal Sector Employees, Employers",
        "state": "All India (Central)",
        "description": "Incentivizes employers to generate new employment in the formal sector by having the government pay the full 12% employer provident fund (EPF) contribution.",
        "benefits": "Government pays entire 12% employer contribution towards EPF and EPS for new employees for their first 3 years of employment.",
        "eligibility_criteria": "New employees registered with EPFO earning wage up to Rs 15,000 per month in establishments registered under EPF Act.",
        "application_procedure": "Employer submits online monthly return through EPFO Unified Portal with employee Universal Account Number (UAN).",
        "official_website": "https://pmrpy.gov.in"
    },
    {
        "id": 84,
        "scheme_name": "Aatmanirbhar Bharat Rojgar Yojana (ABRY)",
        "category": "Employment, Skills & Livelihood",
        "beneficiary_group": "Formal Sector Workers and Small Enterprises",
        "state": "All India (Central)",
        "description": "Post-pandemic economic stimulus package incentivizing employers to re-hire laid-off employees and create new formal job positions.",
        "benefits": "Government provides 24% of wages (both 12% employee and 12% employer EPF contribution) for establishments with up to 1,000 workers.",
        "eligibility_criteria": "Employees earning less than Rs 15,000 per month hired in establishments adding new workers.",
        "application_procedure": "Processed directly through the EPFO employer electronic filing system.",
        "official_website": "https://www.epfindia.gov.in"
    },
    {
        "id": 85,
        "scheme_name": "e-Shram Portal (National Database of Unorganized Workers)",
        "category": "Employment, Skills & Livelihood",
        "beneficiary_group": "Migrant Workers, Construction Labour, Gig Workers, Domestic Workers",
        "state": "All India (Central)",
        "description": "National centralized database of unorganized workers seeded with Aadhaar, providing a 12-digit universal account number (UAN) card for welfare benefits.",
        "benefits": "Free e-Shram card, accidental death insurance cover up to Rs 2 Lakh, and seamless access to central/state social security welfare funds.",
        "eligibility_criteria": "Unorganized workers aged 16 to 59 years who are not members of EPFO or ESIC and not income tax payers.",
        "application_procedure": "Self-register on eshram.gov.in with Aadhaar and bank details, or visit CSC center.",
        "official_website": "https://eshram.gov.in"
    },

    # =========================================================================
    # 8. BANKING, FINANCIAL SERVICES & MSME (10 Schemes)
    # =========================================================================
    {
        "id": 86,
        "scheme_name": "Pradhan Mantri Mudra Yojana (PMMY)",
        "category": "Banking, Financial Services & MSME",
        "beneficiary_group": "Micro Enterprises, Small Shopkeepers, Artisans, Women",
        "state": "All India (Central)",
        "description": "Provides collateral-free institutional credit up to Rs 10 Lakh to micro and small non-corporate, non-farm business units to foster self-employment.",
        "benefits": "Collateral-free loans in three tiers: Shishu (up to Rs 50,000), Kishore (Rs 50,000 to Rs 5 Lakh), and Tarun (Rs 5 Lakh to Rs 10 Lakh) with affordable interest rates.",
        "eligibility_criteria": "Small business owners, shopkeepers, fruit/vegetable vendors, artisans, micro-manufacturers, and service providers.",
        "application_procedure": "Apply on the Udyamimitra portal (udyamimitra.in) or visit any commercial, cooperative, or Regional Rural Bank.",
        "official_website": "https://www.mudra.org.in"
    },
    {
        "id": 87,
        "scheme_name": "Stand Up India Scheme",
        "category": "Banking, Financial Services & MSME",
        "beneficiary_group": "Scheduled Caste (SC), Scheduled Tribe (ST), and Women Entrepreneurs",
        "state": "All India (Central)",
        "description": "Facilitates bank loans between Rs 10 Lakh and Rs 1 Crore to at least one SC/ST borrower and at least one woman borrower per bank branch for greenfield enterprises.",
        "benefits": "Composite loan (term loan and working capital) from Rs 10 Lakh to Rs 100 Lakh covering up to 85% of project cost for starting manufacturing, services, or trading firms.",
        "eligibility_criteria": "SC/ST and women entrepreneurs aged 18+ launching first-time greenfield commercial businesses.",
        "application_procedure": "Apply online at standupmitra.in or directly through any commercial bank branch.",
        "official_website": "https://www.standupmitra.in"
    },
    {
        "id": 88,
        "scheme_name": "Pradhan Mantri Jan-Dhan Yojana (PMJDY)",
        "category": "Banking, Financial Services & MSME",
        "beneficiary_group": "All Unbanked Citizens, Households",
        "state": "All India (Central)",
        "description": "National mission for comprehensive financial inclusion ensuring universal access to banking facilities with zero minimum balance requirement.",
        "benefits": "Zero balance savings account, free RuPay debit card, inbuilt Rs 2 Lakh accidental insurance cover, and Rs 10,000 overdraft facility.",
        "eligibility_criteria": "Any Indian citizen aged 10 years and above who does not already have a bank account.",
        "application_procedure": "Walk into any bank branch or Bank Mitra kiosk with Aadhaar and passport-size photograph.",
        "official_website": "https://pmjdy.gov.in"
    },
    {
        "id": 89,
        "scheme_name": "Pradhan Mantri Jeevan Jyoti Bima Yojana (PMJJBY)",
        "category": "Banking, Financial Services & MSME",
        "beneficiary_group": "All Bank Account Holders aged 18 to 50",
        "state": "All India (Central)",
        "description": "One-year renewable life insurance scheme offering high life risk coverage at an affordable annual premium of Rs 436.",
        "benefits": "Life insurance sum assured of Rs 2,00,000 paid to the nominee in case of death of the insured due to any cause.",
        "eligibility_criteria": "Individuals aged 18 to 50 years holding an active savings bank account with auto-debit consent.",
        "application_procedure": "Enrolled through bank branches or internet banking by submitting simple consent-cum-declaration form.",
        "official_website": "https://www.jansuraksha.gov.in"
    },
    {
        "id": 90,
        "scheme_name": "Pradhan Mantri Suraksha Bima Yojana (PMSBY)",
        "category": "Banking, Financial Services & MSME",
        "beneficiary_group": "All Bank Account Holders aged 18 to 70",
        "state": "All India (Central)",
        "description": "World's most affordable accident insurance scheme providing financial protection against accidental death or permanent disability.",
        "benefits": "Rs 2,00,000 for accidental death or permanent total disability, and Rs 1,00,000 for permanent partial disability for an annual premium of just Rs 20.",
        "eligibility_criteria": "Individuals aged 18 to 70 years holding a savings bank account with auto-debit facility.",
        "application_procedure": "Enable auto-debit of Rs 20/year through SMS, mobile banking, or bank branch visit.",
        "official_website": "https://www.jansuraksha.gov.in"
    },
    {
        "id": 91,
        "scheme_name": "Prime Minister Employment Generation Programme (PMEGP)",
        "category": "Banking, Financial Services & MSME",
        "beneficiary_group": "New Entrepreneurs, Self Help Groups, Artisans",
        "state": "All India (Central)",
        "description": "Credit-linked subsidy programme to generate self-employment opportunities through establishment of micro-enterprises in non-farm sectors.",
        "benefits": "Loans up to Rs 50 Lakh for manufacturing and Rs 20 Lakh for services, with government margin money subsidy between 15% and 35% of project cost.",
        "eligibility_criteria": "Individuals aged 18+ with minimum 8th class pass for projects above Rs 10 Lakh in manufacturing or Rs 5 Lakh in services.",
        "application_procedure": "Apply online on the KVIC PMEGP e-portal (kviconline.gov.in).",
        "official_website": "https://www.kviconline.gov.in/pmegpeportal/pmegphome/index.jsp"
    },
    {
        "id": 92,
        "scheme_name": "Credit Guarantee Fund Trust for Micro and Small Enterprises (CGTMSE)",
        "category": "Banking, Financial Services & MSME",
        "beneficiary_group": "Micro and Small Enterprise (MSE) Entrepreneurs",
        "state": "All India (Central)",
        "description": "Makes available collateral-free credit to micro and small businesses by providing credit guarantee to lending institutions.",
        "benefits": "Collateral-free credit facility up to Rs 5 Crore (fund and non-fund based) covered by guarantee up to 85% for micro-enterprises.",
        "eligibility_criteria": "New and existing micro and small enterprises engaged in manufacturing or service activities.",
        "application_procedure": "Sanctioned directly by commercial banks and NBFCs registered as Member Lending Institutions (MLIs) of CGTMSE.",
        "official_website": "https://www.cgtmse.in"
    },
    {
        "id": 93,
        "scheme_name": "PM Vishwakarma Scheme",
        "category": "Banking, Financial Services & MSME",
        "beneficiary_group": "Traditional Artisans and Craftspeople (18 Trades)",
        "state": "All India (Central)",
        "description": "Holistic welfare program supporting traditional artisans and craftspeople (carpenters, blacksmiths, goldsmiths, potters, cobblers, tailors).",
        "benefits": "Free skill training with Rs 500/day stipend, Rs 15,000 modern toolkit grant, and collateral-free enterprise loans up to Rs 3 Lakh at 5% interest.",
        "eligibility_criteria": "Artisans engaged in one of the 18 traditional family-based craft trades aged 18+, with only one member per family.",
        "application_procedure": "Register at nearest Common Service Centre (CSC) or through pmvishwakarma.gov.in with biometric verification.",
        "official_website": "https://pmvishwakarma.gov.in"
    },
    {
        "id": 94,
        "scheme_name": "Emergency Credit Line Guarantee Scheme (ECLGS)",
        "category": "Banking, Financial Services & MSME",
        "beneficiary_group": "MSME Borrowers, Business Enterprises",
        "state": "All India (Central)",
        "description": "Fully guaranteed emergency credit line to help businesses and MSMEs meet operational liabilities and restart business operations.",
        "benefits": "100% guarantee coverage by NCGTC on collateral-free emergency credit loans with capped interest rates and moratorium on principal repayment.",
        "eligibility_criteria": "MSME borrowers and enterprises with existing loan accounts classified as standard.",
        "application_procedure": "Offered automatically by scheduled commercial banks and financial institutions to existing borrowers.",
        "official_website": "https://www.eclgs.com"
    },
    {
        "id": 95,
        "scheme_name": "Venture Capital Fund for Scheduled Castes (VCF-SC)",
        "category": "Banking, Financial Services & MSME",
        "beneficiary_group": "SC Entrepreneurs Starting Innovative Ventures",
        "state": "All India (Central)",
        "description": "Promotes entrepreneurship among Scheduled Caste youth by providing concessional venture capital equity and debt funding for innovative business ventures.",
        "benefits": "Financial funding from Rs 20 Lakh up to Rs 15 Crore with low concessional interest rate of 4% to 8% p.a.",
        "eligibility_criteria": "Companies or ventures having at least 51% shareholding owned by Scheduled Caste entrepreneurs for the preceding 12 months.",
        "application_procedure": "Submit business project proposal to IFCI Venture Capital Funds Limited.",
        "official_website": "https://vcfsc.in"
    },

    # =========================================================================
    # 9. SANITATION, CLEAN ENERGY & ENVIRONMENT (5 Schemes)
    # =========================================================================
    {
        "id": 96,
        "scheme_name": "Pradhan Mantri Ujjwala Yojana (PMUY 2.0)",
        "category": "Sanitation, Clean Energy & Environment",
        "beneficiary_group": "Below Poverty Line (BPL) Rural Women",
        "state": "All India (Central)",
        "description": "Distributes free LPG cooking gas connections to women of poor households to replace smoke-filled traditional biomass fuels and safeguard health.",
        "benefits": "Free LPG connection with government-funded security deposit for cylinder, pressure regulator, safety hose pipe, first LPG refill, and free stove.",
        "eligibility_criteria": "Adult woman belonging to a BPL household or poor family with no existing LPG connection in the same household.",
        "application_procedure": "Apply online at pmuy.gov.in or submit form at nearest LPG gas distributor (Indane, Bharatgas, HP Gas).",
        "official_website": "https://pmuy.gov.in"
    },
    {
        "id": 97,
        "scheme_name": "Swachh Bharat Mission - Gramin (SBM-G)",
        "category": "Sanitation, Clean Energy & Environment",
        "beneficiary_group": "Rural Households without Individual Toilets",
        "state": "All India (Central)",
        "description": "Ensures Open Defecation Free (ODF) rural India by constructing individual household latrines (IHHL) and community sanitary complexes.",
        "benefits": "Direct cash incentive of Rs 12,000 for constructing a dual-pit hygienic household toilet.",
        "eligibility_criteria": "Rural households, BPL families, and SC/ST/small and marginal farmers lacking a sanitary household toilet.",
        "application_procedure": "Register on sbm.gov.in or apply through Gram Panchayat with photo verification of toilet pit construction.",
        "official_website": "https://swachhbharatmission.gov.in"
    },
    {
        "id": 98,
        "scheme_name": "PM Surya Ghar: Muft Bijli Yojana",
        "category": "Sanitation, Clean Energy & Environment",
        "beneficiary_group": "Residential Households Seeking Rooftop Solar",
        "state": "All India (Central)",
        "description": "Flagship renewable energy initiative to light up 1 crore households by providing rooftop solar panel installations and free electricity.",
        "benefits": "Direct subsidy up to Rs 30,000 for 1 kW, Rs 60,000 for 2 kW, and Rs 78,000 for 3 kW systems, resulting in up to 300 units of free electricity every month.",
        "eligibility_criteria": "Indian citizens with residential roof ownership and valid domestic consumer electricity connection.",
        "application_procedure": "Register on the National Rooftop Solar portal (pmsuryaghar.gov.in) with electricity consumer number.",
        "official_website": "https://pmsuryaghar.gov.in"
    },
    {
        "id": 99,
        "scheme_name": "PM-KUSUM (Kisan Urja Suraksha evam Utthaan Mahabhiyan)",
        "category": "Sanitation, Clean Energy & Environment",
        "beneficiary_group": "Farmers, Water User Associations",
        "state": "All India (Central)",
        "description": "Enables farmers to install standalone solar agriculture pumps, solarize grid-connected pumps, and set up small solar power plants on barren land.",
        "benefits": "60% capital subsidy (30% Central + 30% State) on solar water pumps, with 30% bank loan, requiring only 10% farmer upfront contribution.",
        "eligibility_criteria": "Individual farmers, cooperatives, panchayats, and Farmer Producer Organizations (FPOs).",
        "application_procedure": "Apply through the State Renewable Energy Development Agency portal.",
        "official_website": "https://pmkusum.mnre.gov.in"
    },
    {
        "id": 100,
        "scheme_name": "Jal Jeevan Mission (Har Ghar Jal)",
        "category": "Sanitation, Clean Energy & Environment",
        "beneficiary_group": "All Rural Households, Village Schools & Anganwadis",
        "state": "All India (Central)",
        "description": "Ensures every rural household receives safe and adequate drinking water through an individual Functional Household Tap Connection (FHTC).",
        "benefits": "Free installation of piped drinking water tap connections delivering at least 55 liters per capita per day of certified potable water.",
        "eligibility_criteria": "All rural households in villages across India lacking piped municipal tap water connections.",
        "application_procedure": "Executed at the community level through Village Water and Sanitation Committees (Pani Samitis) and Gram Panchayats.",
        "official_website": "https://jaljeevanmission.gov.in"
    }
]


def update_csv():
    csv_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "nlp-service", "data", "schemes.csv"))
    print(f"Writing 100 schemes to CSV: {csv_path}")
    df = pd.DataFrame(SCHEMES_100)
    df.to_csv(csv_path, index=False, encoding="utf-8")
    print(f"Successfully saved {len(df)} schemes to {csv_path}")
    return df


def update_mysql(df):
    print("Connecting to MySQL on port 3307...")
    conn = mysql.connector.connect(
        host="127.0.0.1",
        port=3307,
        user="root",
        password="Tanisha@22",
        database="schemesaathi_db"
    )
    cursor = conn.cursor()

    print("Truncating schemes table to ensure clean sequential 1-100 IDs...")
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
    cursor.execute("TRUNCATE TABLE schemes;")
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")

    insert_sql = """
    INSERT INTO schemes (
        id, scheme_name, description, benefits, eligibility_criteria,
        category, beneficiary_group, state, application_procedure,
        official_website, created_at, updated_at
    ) VALUES (
        %s, %s, %s, %s, %s,
        %s, %s, %s, %s,
        %s, %s, %s
    )
    """

    now = datetime.datetime.now()
    records = []
    for _, row in df.iterrows():
        records.append((
            int(row["id"]),
            str(row["scheme_name"]),
            str(row["description"]),
            str(row["benefits"]),
            str(row["eligibility_criteria"]),
            str(row["category"]),
            str(row["beneficiary_group"]),
            str(row["state"]),
            str(row["application_procedure"]),
            str(row["official_website"]),
            now,
            now
        ))

    print(f"Inserting {len(records)} schemes into MySQL table 'schemes'...")
    cursor.executemany(insert_sql, records)
    conn.commit()

    cursor.execute("SELECT COUNT(*) FROM schemes;")
    count = cursor.fetchone()[0]
    print(f"Verification: Total records in MySQL schemes table: {count}")

    cursor.close()
    conn.close()
    return count


if __name__ == "__main__":
    df = update_csv()
    count = update_mysql(df)
    print(f"\nAll operations completed! 100 schemes saved and synchronized to MySQL and schemes.csv.")
