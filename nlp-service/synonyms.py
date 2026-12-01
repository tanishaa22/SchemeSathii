"""
SchemeSaathi - Domain Query Expansion & Welfare Lexicon Module
=============================================================
This module implements Query Expansion, an established Information Retrieval (IR)
technique designed to bridge the vocabulary gap between colloquial citizen queries
(including Hindi / Hinglish terms) and formal government scheme documentation.

The Semantic Gap Problem:
- Citizens search: "beej kheti", "kisan tractor loan", "dawai ke liye paise", "ladki ki padhai"
- Government documents state: "Sub-Mission on Seeds and Planting Material", "PM-KISAN",
  "Ayushman Bharat Pradhan Mantri Jan Arogya Yojana", "Beti Bachao Beti Padhao"

Without query expansion, keyword/TF-IDF models give low relevance because of zero
literal token overlap. Query expansion augments the query with domain-relevant synonyms,
massively boosting recall and topical precision without requiring heavy neural networks.
"""

from typing import List, Dict, Set
from preprocessing import clean_text, tokenize_text, remove_stopwords, lemmatize_tokens

# Domain-specific synonym dictionary mapping informal/vernacular/Hinglish concepts
# to official government welfare terms
WELFARE_DOMAIN_SYNONYMS: Dict[str, List[str]] = {
    # 1. Financial / Money / Assistance / Hinglish
    "money": ["financial", "assistance", "grant", "aid", "subsidy", "rupees"],
    "paisa": ["financial", "assistance", "grant", "money", "subsidy", "support"],
    "paise": ["financial", "assistance", "grant", "money", "subsidy", "support"],
    "rupaye": ["financial", "assistance", "grant", "money", "subsidy"],
    "roopaye": ["financial", "assistance", "grant", "money", "subsidy"],
    "dhan": ["financial", "assistance", "money", "fund"],
    "help": ["assistance", "support", "aid", "welfare", "benefit"],
    "madad": ["assistance", "support", "aid", "welfare", "relief", "help"],
    "sahayata": ["assistance", "support", "aid", "relief", "welfare"],
    "sahayta": ["assistance", "support", "aid", "relief", "welfare"],
    "anudan": ["subsidy", "grant", "financial", "assistance"],
    "aid": ["assistance", "financial", "support", "relief"],
    "fund": ["financial", "grant", "assistance", "scheme"],
    "subsidy": ["financial", "assistance", "concession", "grant"],
    "cash": ["financial", "assistance", "direct", "benefit", "transfer"],
    "samman": ["kisan", "support", "financial", "assistance"],
    
    # 2. Agriculture, Farming & Rural (English & Hinglish)
    "kheti": ["farming", "agriculture", "farmer", "crop", "cultivator", "kisan"],
    "khet": ["farming", "agriculture", "farmer", "crop", "land"],
    "kisan": ["farmer", "agriculture", "farming", "crop", "samman", "cultivator"],
    "kisano": ["farmer", "agriculture", "farming", "crop", "cultivator"],
    "farmer": ["kisan", "agriculture", "farming", "crop", "cultivator", "landholding"],
    "farmers": ["kisan", "agriculture", "farming", "crop", "cultivator", "landholding"],
    "krishi": ["agriculture", "farming", "farmer", "crop", "kisan"],
    "beej": ["seed", "seeds", "crop", "agriculture", "farming", "subsidy"],
    "bija": ["seed", "seeds", "crop", "agriculture", "farming"],
    "bij": ["seed", "seeds", "crop", "agriculture", "farming"],
    "seed": ["agriculture", "farming", "crop", "subsidy", "seeds"],
    "seeds": ["agriculture", "farming", "crop", "subsidy", "seed"],
    "khad": ["fertilizer", "soil", "subsidy", "agriculture", "nutrients"],
    "urvarak": ["fertilizer", "soil", "subsidy", "agriculture"],
    "fertilizer": ["agriculture", "subsidy", "farming", "crop", "soil"],
    "fasal": ["crop", "harvest", "farming", "insurance", "damage", "agriculture"],
    "fasle": ["crop", "harvest", "farming", "insurance", "damage"],
    "faslo": ["crop", "harvest", "farming", "insurance", "damage"],
    "crop": ["agriculture", "harvest", "farming", "loss", "kisan", "insurance"],
    "crops": ["agriculture", "harvest", "farming", "loss", "kisan", "insurance"],
    "damage": ["loss", "calamity", "insurance", "compensation", "adverse"],
    "loss": ["damage", "compensation", "insurance", "calamity", "crop"],
    "sinchai": ["irrigation", "water", "pump", "kusum", "agriculture"],
    "paani": ["water", "irrigation", "pump", "drinking"],
    "jal": ["water", "irrigation", "mission", "clean"],
    "irrigation": ["sinchayee", "water", "pump", "kusum", "agriculture"],
    "tractor": ["agriculture", "farm", "machinery", "subsidy", "equipment"],
    "mandi": ["market", "enam", "agriculture", "trade", "crop"],
    "karz": ["loan", "credit", "kcc", "financing", "subsidy"],
    "karza": ["loan", "credit", "kcc", "financing", "subsidy"],
    "rin": ["loan", "credit", "financing", "subsidy"],
    "pashu": ["animal", "husbandry", "dairy", "livestock", "cattle"],
    "gaay": ["cow", "dairy", "cattle", "livestock", "animal"],
    "dairy": ["milk", "animal", "husbandry", "cattle", "livestock"],
    "machhli": ["fisheries", "matsya", "aquaculture", "fish"],
    "matsya": ["fisheries", "aquaculture", "fish", "sampada"],
    
    # 3. Healthcare & Medical (English & Hinglish)
    "dawai": ["medicine", "medical", "treatment", "health", "healthcare", "ayushman"],
    "dawa": ["medicine", "medical", "treatment", "health", "healthcare", "ayushman"],
    "dawaii": ["medicine", "medical", "treatment", "health", "healthcare"],
    "dawaai": ["medicine", "medical", "treatment", "health", "healthcare"],
    "ilaaj": ["treatment", "medical", "hospital", "healthcare", "ayushman"],
    "ilaj": ["treatment", "medical", "hospital", "healthcare", "ayushman"],
    "upchar": ["treatment", "medical", "hospital", "healthcare"],
    "aspataal": ["hospital", "medical", "healthcare", "treatment", "ayushman"],
    "aspatal": ["hospital", "medical", "healthcare", "treatment", "ayushman"],
    "hospital": ["healthcare", "health", "medical", "treatment", "ayushman", "hospitalization"],
    "doctor": ["medical", "hospital", "treatment", "health", "healthcare"],
    "medicine": ["medical", "health", "treatment", "healthcare", "drug", "aushadhi"],
    "medicines": ["medical", "health", "treatment", "healthcare", "drug"],
    "aushadhi": ["medicine", "pharmacy", "medical", "health"],
    "treatment": ["medical", "hospital", "healthcare", "health", "care"],
    "health": ["healthcare", "medical", "hospital", "ayushman", "arogya", "swasthya"],
    "swasthya": ["health", "healthcare", "medical", "ayushman", "arogya"],
    "sehat": ["health", "medical", "healthcare", "treatment"],
    "arogya": ["health", "healthcare", "medical", "ayushman"],
    "bimar": ["disease", "illness", "health", "medical", "patient"],
    "bimari": ["disease", "illness", "health", "medical", "treatment"],
    "illness": ["disease", "health", "medical", "treatment", "patient"],
    "disease": ["illness", "health", "medical", "treatment", "hospital"],
    "bima": ["insurance", "assurance", "coverage", "premium", "policy"],
    "insurance": ["assurance", "coverage", "premium", "policy", "claim", "bima"],
    "ayushman": ["health", "hospital", "medical", "treatment", "insurance"],

    # 4. Education & Students (English & Hinglish)
    "padhai": ["education", "study", "student", "scholarship", "learning", "college"],
    "padhai-likhai": ["education", "study", "student", "school"],
    "chhatra": ["student", "scholarship", "education", "college", "school"],
    "chhatro": ["student", "scholarship", "education", "college"],
    "vidyarthi": ["student", "scholarship", "education", "college"],
    "chhatravriti": ["scholarship", "stipend", "financial", "education", "fees"],
    "chhatravritti": ["scholarship", "stipend", "financial", "education", "fees"],
    "wazifa": ["scholarship", "stipend", "financial", "education"],
    "fee": ["tuition", "scholarship", "education", "stipend", "admission"],
    "fees": ["tuition", "scholarship", "education", "stipend", "admission"],
    "college": ["higher", "education", "university", "student", "degree", "post", "matric"],
    "school": ["education", "student", "matric", "scholarship", "vidya"],
    "student": ["scholarship", "education", "college", "matric", "studies"],
    "students": ["scholarship", "education", "college", "matric", "studies"],
    "study": ["education", "scholarship", "college", "student"],
    "studies": ["education", "scholarship", "college", "student"],
    "shiksha": ["education", "scholarship", "learning", "student"],
    "vidya": ["education", "scholarship", "learning", "student", "lakshmi"],
    "scholarship": ["stipend", "financial", "education", "student", "matric", "fellowship"],
    "laptop": ["computer", "education", "student", "digital", "technology"],
    "hostel": ["accommodation", "student", "residence", "education"],

    # 5. Women, Children & Girls (English & Hinglish)
    "mahila": ["women", "woman", "female", "maternity", "widow", "empowerment"],
    "mahilaye": ["women", "woman", "female", "empowerment"],
    "mahilaon": ["women", "female", "woman", "empowerment"],
    "aurat": ["women", "woman", "female", "mother"],
    "stri": ["women", "female", "empowerment"],
    "nari": ["women", "female", "empowerment", "shakti"],
    "girl": ["daughter", "female", "woman", "sukanya", "kanyashree", "child"],
    "girls": ["daughter", "female", "woman", "sukanya", "kanyashree", "child"],
    "ladki": ["girl", "daughter", "female", "sukanya", "child", "education"],
    "ladkiyo": ["girl", "daughter", "female", "education", "sukanya"],
    "kanya": ["girl", "daughter", "female", "sukanya", "child"],
    "beti": ["girl", "daughter", "female", "sukanya", "child", "bachao"],
    "balika": ["girl", "daughter", "child", "female"],
    "daughter": ["girl", "female", "child", "sukanya", "samriddhi"],
    "woman": ["women", "female", "girl", "mahila", "maternity", "mother"],
    "women": ["woman", "female", "girl", "mahila", "maternity", "mother"],
    "female": ["women", "woman", "girl", "mahila"],
    "mother": ["maternity", "maternal", "pregnant", "lactating", "infant"],
    "maa": ["mother", "maternity", "pregnant", "woman"],
    "pregnant": ["maternity", "mother", "infant", "nutrition", "vandana"],
    "garbhwati": ["pregnant", "maternity", "mother", "infant", "nutrition", "vandana"],
    "prasuti": ["maternity", "mother", "delivery", "pregnant", "infant"],
    "maternity": ["mother", "pregnant", "child", "nutrition", "vandana"],
    "widow": ["pension", "destitute", "women", "social", "assistance", "indira"],
    "vidhwa": ["widow", "pension", "destitute", "women", "assistance"],
    "vidva": ["widow", "pension", "destitute", "women"],

    # 6. Housing & Shelter & Sanitation (English & Hinglish)
    "house": ["housing", "awas", "shelter", "home", "pucca", "construction"],
    "home": ["housing", "awas", "shelter", "house", "pucca", "dwelling"],
    "housing": ["awas", "shelter", "house", "pucca", "home"],
    "shelter": ["housing", "awas", "house", "home", "residence"],
    "awas": ["housing", "house", "shelter", "pucca", "home"],
    "ghar": ["house", "housing", "awas", "shelter", "pucca", "home", "construction"],
    "makan": ["house", "housing", "awas", "shelter", "pucca", "home", "construction"],
    "makaan": ["house", "housing", "awas", "shelter", "pucca", "home"],
    "chhat": ["roof", "shelter", "housing", "house", "home"],
    "pucca": ["housing", "house", "construction", "awas"],
    "kutcha": ["pucca", "housing", "house", "awas", "home"],
    "jhopdi": ["housing", "pucca", "awas", "house"],
    "flat": ["housing", "residential", "apartment", "awas"],
    "toilet": ["sanitation", "swachh", "cleanliness", "hygiene", "latrine"],
    "sochalay": ["toilet", "sanitation", "swachh", "cleanliness", "hygiene"],
    "shauchalay": ["toilet", "sanitation", "swachh", "cleanliness", "hygiene"],
    "safai": ["swachh", "sanitation", "cleanliness", "hygiene"],
    "swachh": ["sanitation", "toilet", "cleanliness", "bharat", "hygiene"],

    # 7. Employment, Skills & Jobs (English & Hinglish)
    "job": ["employment", "skill", "training", "rozgar", "work", "apprentice", "stipend"],
    "jobs": ["employment", "skill", "training", "rozgar", "work", "apprentice"],
    "naukri": ["employment", "job", "work", "skill", "training", "rozgar"],
    "naukari": ["employment", "job", "work", "skill", "training", "rozgar"],
    "rojgar": ["employment", "job", "work", "swarozgar", "livelihood"],
    "rozgar": ["employment", "job", "work", "swarozgar", "livelihood"],
    "employment": ["job", "skill", "training", "rozgar", "work", "livelihood"],
    "work": ["employment", "job", "labour", "shramik", "rozgar"],
    "kam": ["work", "job", "employment", "labour", "rozgar"],
    "kaam": ["work", "job", "employment", "labour", "rozgar"],
    "unemployed": ["employment", "job", "skill", "training", "youth", "rozgar"],
    "skill": ["training", "employment", "apprenticeship", "vocational", "kaushal"],
    "kaushal": ["skill", "training", "employment", "development", "pradhan mantri"],
    "training": ["skill", "apprentice", "vocational", "employment", "capacity"],
    "apprentice": ["training", "stipend", "skill", "employment", "industry"],
    "mazdoor": ["labour", "worker", "shramik", "unorganized", "shram"],
    "shramik": ["labour", "worker", "unorganized", "shram", "employment"],
    "kamgar": ["worker", "labour", "shramik", "employment"],
    "labour": ["worker", "shramik", "unorganized", "shram", "mazdoor"],

    # 8. Business, Loans & Entrepreneurship (English & Hinglish)
    "loan": ["credit", "borrow", "financing", "mudra", "kcc", "interest", "subsidy", "bank"],
    "credit": ["loan", "borrow", "financing", "card", "banking"],
    "business": ["enterprise", "msme", "entrepreneur", "self", "employment", "swarozgar", "mudra", "venture"],
    "vyapar": ["business", "enterprise", "msme", "mudra", "self-employed"],
    "dukaan": ["shop", "business", "micro", "mudra", "loan"],
    "karobar": ["business", "enterprise", "msme", "mudra", "work"],
    "dhandha": ["business", "enterprise", "msme", "self-employed"],
    "shop": ["business", "enterprise", "micro", "mudra", "loan"],
    "startup": ["entrepreneur", "innovation", "business", "seed", "fund"],
    "swarozgar": ["self-employed", "business", "entrepreneur", "msme", "mudra"],

    # 9. Senior Citizens, Pension & Widows (English & Hinglish)
    "pension": ["old", "age", "elderly", "senior", "citizen", "widow", "vridha", "social", "assistance"],
    "elderly": ["senior", "citizen", "old", "age", "pension", "vridha"],
    "senior": ["elderly", "citizen", "old", "age", "pension"],
    "old": ["elderly", "senior", "age", "pension", "vridha"],
    "budhapa": ["old", "age", "pension", "elderly", "senior", "citizen"],
    "buddha": ["old", "age", "pension", "elderly", "senior"],
    "buddhe": ["old", "age", "pension", "elderly", "senior"],
    "vriddha": ["old", "age", "pension", "elderly", "senior"],
    "vridha": ["old", "age", "pension", "elderly", "senior"],

    # 10. Low Income, Poor & Vulnerable (English & Hinglish)
    "poor": ["bpl", "poverty", "low", "income", "weaker", "underprivileged", "economically", "vulnerable"],
    "garib": ["poor", "bpl", "poverty", "low", "income", "ration", "subsidy"],
    "gareeb": ["poor", "bpl", "poverty", "low", "income", "ration", "subsidy"],
    "nirdhan": ["poor", "bpl", "poverty", "destitute", "subsidy"],
    "poverty": ["poor", "bpl", "low", "income", "weaker", "deprived"],
    "bpl": ["poor", "below", "poverty", "line", "ration", "subsidy"],
    "ration": ["food", "grain", "pds", "subsidy", "poor", "nfsa"],
    "anaj": ["grain", "food", "ration", "subsidy", "wheat", "rice"],
    "chawal": ["rice", "grain", "food", "ration"],
    "gehun": ["wheat", "grain", "food", "ration"],
    "gas": ["ujjwala", "cylinder", "lpg", "cooking", "clean", "fuel"],
    "cylinder": ["lpg", "gas", "ujjwala", "cooking", "subsidy"],
    "chulha": ["cooking", "gas", "lpg", "ujjwala", "clean"],
    "bijli": ["electricity", "power", "solar", "energy", "kusum"],
    "urja": ["energy", "solar", "power", "kusum", "electricity"],
    "solar": ["energy", "power", "kusum", "electricity", "subsidy"],

    # 11. Disability & Assistive Devices (English & Hinglish)
    "disabled": ["divyang", "disability", "handicapped", "assistive", "prosthetic", "impairment"],
    "disability": ["divyang", "disabled", "handicapped", "assistive", "prosthetic", "pension"],
    "divyang": ["disabled", "disability", "handicapped", "assistive", "prosthetic"],
    "viklang": ["disabled", "disability", "handicapped", "assistive", "pension"],

    # 12. General Scheme Intent Terms
    "yojana": ["scheme", "yojana", "mission", "programme"],
    "yojna": ["scheme", "yojana", "mission", "programme"],
    "scheme": ["yojana", "mission", "programme", "welfare", "initiative"],
    "sarkar": ["government", "central", "state", "welfare"],
    "sarkari": ["government", "central", "state", "welfare"]
}


def expand_query_tokens(tokens: List[str], max_synonyms_per_term: int = 5) -> List[str]:
    """
    Expands a list of preprocessed/lemmatized query tokens using the domain thesaurus.
    Appends high-relevance domain vocabulary terms while preventing query dilution.
    
    Example:
    Input:  ["beej", "kheti"]
    Output: ["beej", "kheti", "seed", "seeds", "crop", "agriculture", "farming", "farmer", "cultivator"]
    """
    if not tokens:
        return []
    
    expanded_tokens: List[str] = list(tokens)
    added_terms: Set[str] = set(tokens)
    
    for token in tokens:
        # Check direct match
        synonyms = WELFARE_DOMAIN_SYNONYMS.get(token.lower(), [])
        
        # Add up to max_synonyms_per_term
        for syn in synonyms[:max_synonyms_per_term]:
            if syn not in added_terms:
                expanded_tokens.append(syn)
                added_terms.add(syn)
                
    return expanded_tokens


def expand_query_string(raw_query: str) -> str:
    """
    Complete end-to-end query expansion pipeline:
    1. Clean and tokenize raw query.
    2. Filter stop words (English + Hinglish).
    3. Lemmatize tokens.
    4. Enrich with domain and Hinglish synonyms.
    5. Return normalized expanded string.
    """
    cleaned = clean_text(raw_query)
    tokens = tokenize_text(cleaned)
    filtered = remove_stopwords(tokens)
    lemmatized = lemmatize_tokens(filtered)
    expanded = expand_query_tokens(lemmatized)
    
    return " ".join(expanded)
