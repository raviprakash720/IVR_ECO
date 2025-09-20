"""Government Schemes module for Eco - Smart Farming Companion IVR System.

This module provides information about government schemes and subsidies for farmers.
"""

from .language_handler import translate_text

# Preloaded information about government schemes and subsidies
govt_schemes = {
    "english": {
        "pm_kisan": (
            "Pradhan Mantri Kisan Samman Nidhi or PM-KISAN is a central government scheme that provides income support of 6,000 rupees per year to all farmer families in India, "
            "paid in three equal installments of 2,000 rupees. To register, visit the PM-KISAN portal or contact your local agriculture office."
        ),
        "pmfby": (
            "Pradhan Mantri Fasal Bima Yojana or PMFBY is a crop insurance scheme that provides financial support to farmers in case of crop failure due to natural calamities, "
            "pests, and diseases. The premium rates are very low - 2% for kharif crops, 1.5% for rabi crops, and 5% for annual commercial and horticultural crops."
        ),
        "soil_health_card": (
            "The Soil Health Card Scheme provides soil health cards to farmers, which contain information about the nutrient status of their soil and recommendations on appropriate dosage of nutrients for improving soil health and fertility. "
            "Contact your local agriculture department to get your soil tested."
        ),
        "pmksy": (
            "Pradhan Mantri Krishi Sinchayee Yojana or PMKSY aims to provide irrigation facilities to every farm and improve water use efficiency. "
            "The scheme provides subsidies for micro-irrigation systems like drip and sprinkler irrigation."
        ),
        "interest_subvention": (
            "The Interest Subvention Scheme provides short-term crop loans up to 3 lakh rupees at a subsidized interest rate of 7% per annum. "
            "An additional 3% interest subvention is provided to farmers who repay their loans promptly, effectively reducing the interest rate to 4%."
        )
    },
    "telugu": {
        "pm_kisan": (
            "ప్రధాన మంత్రి కిసాన్ సమ్మాన్ నిధి లేదా పీఎం-కిసాన్ అనేది భారతదేశంలోని అన్ని రైతు కుటుంబాలకు సంవత్సరానికి 6,000 రూపాయల ఆదాయ మద్దతును అందించే కేంద్ర ప్రభుత్వ పథకం, "
            "ఇది 2,000 రూపాయల మూడు సమాన వాయిదాలలో చెల్లించబడుతుంది. నమోదు చేసుకోవడానికి, PM-KISAN పోర్టల్‌ను సందర్శించండి లేదా మీ స్థానిక వ్యవసాయ కార్యాలయాన్ని సంప్రదించండి."
        ),
        "pmfby": (
            "ప్రధాన మంత్రి ఫసల్ బీమా యోజన లేదా PMFBY అనేది సహజ విపత్తులు, తెగుళ్లు మరియు వ్యాధుల కారణంగా పంట విఫలమైన సందర్భంలో రైతులకు ఆర్థిక సహాయం అందించే పంట బీమా పథకం, "
            "ప్రీమియం రేట్లు చాలా తక్కువగా ఉన్నాయి - ఖరీఫ్ పంటలకు 2%, రబీ పంటలకు 1.5% మరియు వార్షిక వాణిజ్య మరియు ఉద్యాన పంటలకు 5%."
        ),
        "soil_health_card": (
            "సాయిల్ హెల్త్ కార్డ్ స్కీమ్ రైతులకు సాయిల్ హెల్త్ కార్డ్‌లను అందిస్తుంది, ఇందులో వారి నేల పోషక స్థితి మరియు నేల ఆరోగ్యం మరియు సారవంతమైన మెరుగుపరచడానికి పోషకాల తగిన మోతాదు గురించి సిఫార్సులు ఉంటాయి. "
            "మీ నేలను పరీక్షించడానికి మీ స్థానిక వ్యవసాయ శాఖను సంప్రదించండి."
        ),
        "pmksy": (
            "ప్రధాన మంత్రి కృషి సించాయి యోజన లేదా PMKSY ప్రతి పొలానికి నీటిపారుదల సౌకర్యాలను అందించడం మరియు నీటి వినియోగ సామర్థ్యాన్ని మెరుగుపరచడం లక్ష్యంగా పెట్టుకుంది. "
            "ఈ పథకం డ్రిప్ మరియు స్ప్రింక్లర్ ఇరిగేషన్ వంటి సూక్ష్మ-నీటిపారుదల వ్యవస్థలకు సబ్సిడీలను అందిస్తుంది."
        ),
        "interest_subvention": (
            "వడ్డీ సబ్వెన్షన్ పథకం సంవత్సరానికి 7% సబ్సిడీ వడ్డీ రేటుతో 3 లక్షల రూపాయల వరకు స్వల్పకాలిక పంట రుణాలను అందిస్తుంది. "
            "తమ రుణాలను సకాలంలో తిరిగి చెల్లించే రైతులకు అదనంగా 3% వడ్డీ సబ్వెన్షన్ అందించబడుతుంది, దీనివల్ల వడ్డీ రేటు 4%కి తగ్గుతుంది."
        )
    },
    "hindi": {
        "pm_kisan": (
            "प्रधानमंत्री किसान सम्मान निधि या पीएम-किसान एक केंद्रीय सरकारी योजना है जो भारत के सभी किसान परिवारों को 6,000 रुपये प्रति वर्ष की आय सहायता प्रदान करती है, "
            "जो 2,000 रुपये की तीन समान किस्तों में भुगतान की जाती है। पंजीकरण के लिए, पीएम-किसान पोर्टल पर जाएं या अपने स्थानीय कृषि कार्यालय से संपर्क करें।"
        ),
        "pmfby": (
            "प्रधानमंत्री फसल बीमा योजना या पीएमएफबीवाई एक फसल बीमा योजना है जो प्राकृतिक आपदाओं, कीटों और बीमारियों के कारण फसल विफलता के मामले में किसानों को वित्तीय सहायता प्रदान करती है, "
            "प्रीमियम दरें बहुत कम हैं - खरीफ फसलों के लिए 2%, रबी फसलों के लिए 1.5%, और वार्षिक वाणिज्यिक और बागवानी फसलों के लिए 5%।"
        ),
        "soil_health_card": (
            "मृदा स्वास्थ्य कार्ड योजना किसानों को मृदा स्वास्थ्य कार्ड प्रदान करती है, जिसमें उनकी मिट्टी की पोषक स्थिति और मिट्टी के स्वास्थ्य और उर्वरता में सुधार के लिए पोषक तत्वों की उचित खुराक पर सिफारिशें शामिल हैं। "
            "अपनी मिट्टी का परीक्षण करवाने के लिए अपने स्थानीय कृषि विभाग से संपर्क करें।"
        ),
        "pmksy": (
            "प्रधानमंत्री कृषि सिंचाई योजना या पीएमकेएसवाई का उद्देश्य हर खेत को सिंचाई सुविधाएं प्रदान करना और जल उपयोग दक्षता में सुधार करना है। "
            "यह योजना ड्रिप और स्प्रिंकलर सिंचाई जैसी सूक्ष्म-सिंचाई प्रणालियों के लिए सब्सिडी प्रदान करती है।"
        ),
        "interest_subvention": (
            "ब्याज सबवेंशन योजना 7% प्रति वर्ष की सब्सिडी वाली ब्याज दर पर 3 लाख रुपये तक के अल्पकालिक फसल ऋण प्रदान करती है। "
            "समय पर अपने ऋणों का भुगतान करने वाले किसानों को अतिरिक्त 3% ब्याज सबवेंशन प्रदान किया जाता है, जिससे प्रभावी रूप से ब्याज दर 4% तक कम हो जाती है।"
        )
    }
}

def get_govt_schemes_info(language, scheme=None):
    """Get information about government schemes and subsidies.
    
    Args:
        language (str): The language for the response
        scheme (str, optional): The specific scheme to get information about
        
    Returns:
        str: Information about government schemes in the specified language
    """
    # Default to English if language not supported
    if language not in govt_schemes:
        language = "english"
    
    # If a specific scheme is requested
    if scheme and scheme.lower() in govt_schemes[language]:
        return govt_schemes[language][scheme.lower()]
    
    # If no specific scheme is requested, provide a summary of all schemes
    schemes_info = "Here is information about key government schemes for farmers. "
    
    # Add information about PM-KISAN
    schemes_info += govt_schemes[language]["pm_kisan"] + " "
    
    # Add information about PMFBY
    schemes_info += govt_schemes[language]["pmfby"] + " "
    
    # Add information about Soil Health Card
    schemes_info += govt_schemes[language]["soil_health_card"] + " "
    
    # Add information about PMKSY
    schemes_info += govt_schemes[language]["pmksy"] + " "
    
    # Add information about Interest Subvention
    schemes_info += govt_schemes[language]["interest_subvention"]
    
    return schemes_info

def get_scheme_eligibility(language, scheme):
    """Get eligibility criteria for a specific government scheme.
    
    Args:
        language (str): The language for the response
        scheme (str): The specific scheme to get eligibility criteria for
        
    Returns:
        str: Eligibility criteria for the specified scheme in the specified language
    """
    # Eligibility criteria for different schemes
    eligibility = {
        "english": {
            "pm_kisan": "All landholding farmer families are eligible for PM-KISAN, subject to certain exclusions like higher-income tax payers, professionals, institutional landholders, etc.",
            "pmfby": "All farmers, including sharecroppers and tenant farmers, growing notified crops in notified areas are eligible for PMFBY.",
            "soil_health_card": "All farmers are eligible to get their soil tested and receive a Soil Health Card.",
            "pmksy": "All farmers are eligible for PMKSY benefits, with special focus on small and marginal farmers.",
            "interest_subvention": "All farmers who take short-term crop loans up to 3 lakh rupees from banks are eligible for the Interest Subvention Scheme."
        }
    }
    
    # Translate eligibility criteria if not available in requested language
    if language not in eligibility:
        if scheme.lower() in eligibility["english"]:
            return translate_text(eligibility["english"][scheme.lower()], language)
        else:
            return translate_text("Eligibility information for this scheme is not available.", language)
    
    # Return eligibility criteria if available
    if scheme.lower() in eligibility[language]:
        return eligibility[language][scheme.lower()]
    else:
        return "Eligibility information for this scheme is not available."