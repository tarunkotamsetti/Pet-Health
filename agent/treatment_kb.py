"""
Veterinary treatment knowledge base for agentic recommendation engine.
General guidance for research/decision-support — not a substitute for a vet.
"""

TREATMENT_KB = {
    "Bovine Respiratory Disease": {
        "urgency": "High",
        "species": "Cattle",
        "summary": "A complex of respiratory infections common in cattle, often triggered by stress and viral/bacterial pathogens.",
        "immediate_care": [
            "Isolate affected animals to prevent herd spread.",
            "Provide clean, well-ventilated shelter with minimal dust.",
            "Ensure access to fresh water and high-quality feed.",
            "Reduce transport and handling stress immediately.",
        ],
        "treatment": [
            "Veterinary assessment for fever, lung sounds, and nasal discharge.",
            "Antibiotic therapy may be prescribed for secondary bacterial infection.",
            "Anti-inflammatory drugs to reduce lung inflammation.",
            "Supportive fluid therapy for dehydrated animals.",
        ],
        "medications": [
            "Florfenicol or tulathromycin (vet-prescribed antibiotics)",
            "Meloxicam or flunixin meglumine (anti-inflammatory)",
            "Electrolyte solutions for hydration support",
        ],
        "prevention": [
            "Vaccination programs against IBR, BVD, and PI3.",
            "Good ventilation in housing facilities.",
            "Quarantine new animals for 2–3 weeks.",
            "Minimize weaning and transport stress.",
        ],
        "follow_up": "Monitor temperature and respiratory rate daily for 7–14 days. Re-test if symptoms persist.",
    },
    "Bovine Tuberculosis": {
        "urgency": "Critical",
        "species": "Cattle",
        "summary": "A chronic bacterial disease caused by Mycobacterium bovis, reportable in most countries.",
        "immediate_care": [
            "Immediately isolate the animal from the herd.",
            "Contact veterinary authorities — this is a notifiable disease.",
            "Restrict movement of all cattle on the premises.",
            "Use PPE when handling suspected cases.",
        ],
        "treatment": [
            "Official disease control protocols must be followed.",
            "Diagnostic testing: tuberculin skin test, interferon-gamma assay.",
            "Depopulation or long-term antibiotic protocols per government guidelines.",
            "Thorough disinfection of premises and equipment.",
        ],
        "medications": [
            "Multi-drug antibiotic regimens under strict veterinary supervision",
            "No over-the-counter treatment available",
        ],
        "prevention": [
            "Regular herd testing and surveillance programs.",
            "Pasteurization of milk for human consumption.",
            "Biosecurity measures at farm boundaries.",
            "Bacille Calmette-Guérin (BCG) vaccination where approved.",
        ],
        "follow_up": "Mandatory follow-up testing per national tuberculosis eradication programs.",
    },
    "Canine Distemper": {
        "urgency": "Critical",
        "species": "Dogs",
        "summary": "A highly contagious viral disease affecting respiratory, gastrointestinal, and nervous systems.",
        "immediate_care": [
            "Isolate the dog immediately from other pets.",
            "Keep the animal warm and in a stress-free environment.",
            "Clean nasal and ocular discharge gently with warm saline.",
            "Offer palatable, easily digestible food in small portions.",
        ],
        "treatment": [
            "No specific antiviral cure — treatment is supportive.",
            "IV fluids and electrolyte correction for dehydration.",
            "Antibiotics for secondary bacterial infections.",
            "Anticonvulsants if neurological signs develop.",
        ],
        "medications": [
            "Broad-spectrum antibiotics (amoxicillin-clavulanate)",
            "Anti-seizure medications (phenobarbital, if needed)",
            "Vitamin B complex and immune support supplements",
        ],
        "prevention": [
            "Core vaccination (DHPP) starting at 6–8 weeks of age.",
            "Booster vaccinations per veterinary schedule.",
            "Avoid contact with unvaccinated or stray animals.",
        ],
        "follow_up": "Neurological signs may appear weeks after recovery — monitor closely for 4–6 weeks.",
    },
    "Canine Parvovirus": {
        "urgency": "Critical",
        "species": "Dogs",
        "summary": "A highly contagious and potentially fatal viral infection causing severe gastroenteritis, especially in puppies.",
        "immediate_care": [
            "Seek emergency veterinary care immediately — mortality is high without treatment.",
            "Isolate from all other dogs; parvovirus is extremely contagious.",
            "Do not force-feed; withhold food if vomiting is severe.",
            "Disinfect all surfaces with bleach solution (1:32 dilution).",
        ],
        "treatment": [
            "Aggressive IV fluid therapy to combat dehydration.",
            "Anti-nausea medications (maropitant, ondansetron).",
            "Broad-spectrum IV antibiotics for bacterial sepsis prevention.",
            "Plasma transfusions in severe cases.",
        ],
        "medications": [
            "Maropitant (Cerenia) for vomiting",
            "Ampicillin or cephalexin for secondary infections",
            "Electrolyte replacement solutions",
        ],
        "prevention": [
            "Vaccination series starting at 6–8 weeks, boosters every 3–4 weeks until 16 weeks.",
            "Avoid dog parks and public areas until fully vaccinated.",
            "Disinfect environment thoroughly after recovery.",
        ],
        "follow_up": "Hospitalization typically 5–7 days. Reintroduce food gradually after vomiting stops.",
    },
    "Caprine Arthritis Encephalitis": {
        "urgency": "High",
        "species": "Goats",
        "summary": "A retroviral disease causing arthritis, encephalitis in kids, and chronic wasting in adult goats.",
        "immediate_care": [
            "Separate CAE-positive animals from the herd.",
            "Provide soft bedding for arthritic animals.",
            "Ensure easy access to feed and water at ground level.",
            "Keep kids away from infected does — prevent colostrum/milk transmission.",
        ],
        "treatment": [
            "No cure available — management is supportive.",
            "NSAIDs for joint pain and inflammation.",
            "Regular hoof trimming and joint mobility support.",
            "Nutritional support for weight loss.",
        ],
        "medications": [
            "Meloxicam or aspirin (vet-guided dosing for goats)",
            "Vitamin E and selenium supplementation",
            "Pain management per veterinary guidance",
        ],
        "prevention": [
            "CAE-free accredited herd programs.",
            "Heat-treat colostrum (56°C for 1 hour) before feeding kids.",
            "Test and cull positive animals in eradication programs.",
            "Use CAE-negative replacement stock only.",
        ],
        "follow_up": "Lifelong condition — monitor body condition score and mobility monthly.",
    },
    "Equine Infectious Anemia": {
        "urgency": "Critical",
        "species": "Horses",
        "summary": "A viral disease transmitted by blood-sucking insects, also known as swamp fever. Reportable disease.",
        "immediate_care": [
            "Report to veterinary authorities immediately.",
            "Isolate the horse at least 200 yards from other equines.",
            "Implement strict insect control measures.",
            "Avoid any equipment sharing between horses.",
        ],
        "treatment": [
            "No vaccine or cure available.",
            "Supportive care during acute febrile episodes.",
            "Coggins test confirmation required.",
            "Lifetime quarantine or euthanasia per regulatory requirements.",
        ],
        "medications": [
            "Corticosteroids during acute episodes (vet-supervised)",
            "Supportive anti-inflammatory therapy",
        ],
        "prevention": [
            "Annual Coggins (EIA) testing before movement or events.",
            "Insect control: fly sheets, repellents, stable management.",
            "Use single-use needles for all injections.",
            "Quarantine new horses for 60 days with negative Coggins test.",
        ],
        "follow_up": "Infected horses are lifelong carriers — must follow state/federal quarantine regulations.",
    },
    "Equine Influenza": {
        "urgency": "High",
        "species": "Horses",
        "summary": "A highly contagious respiratory viral infection causing fever, coughing, and nasal discharge in horses.",
        "immediate_care": [
            "Rest the horse — no riding or strenuous activity for 3–4 weeks.",
            "Isolate from other horses for at least 14 days.",
            "Ensure good stable ventilation.",
            "Provide dust-free hay and soaked feeds to reduce airway irritation.",
        ],
        "treatment": [
            "Rest is the primary treatment — typically 3–6 weeks.",
            "NSAIDs for fever (phenylbutazone or flunixin).",
            "Antibiotics only if secondary bacterial infection is suspected.",
            "Steam inhalation or nebulization for respiratory comfort.",
        ],
        "medications": [
            "Flunixin meglumine (Banamine) for fever",
            "Doxycycline if secondary infection confirmed",
            "Bronchodilators in severe respiratory cases",
        ],
        "prevention": [
            "Biannual influenza vaccination for competition horses.",
            "Isolate new arrivals for 14 days.",
            "Avoid mixing horses from different yards during outbreaks.",
        ],
        "follow_up": "Return to work only after 3 weeks symptom-free. Gradual return to exercise over 2 weeks.",
    },
    "Kennel Cough": {
        "urgency": "Medium",
        "species": "Dogs",
        "summary": "Infectious tracheobronchitis — a highly contagious respiratory condition in dogs, common in kennels.",
        "immediate_care": [
            "Isolate from other dogs for 10–14 days.",
            "Use a harness instead of collar to reduce throat pressure.",
            "Keep the environment warm, humidified, and dust-free.",
            "Encourage rest and limit excitement/exercise.",
        ],
        "treatment": [
            "Most mild cases resolve in 1–3 weeks with rest.",
            "Cough suppressants (butorphanol, hydrocodone) for severe cough.",
            "Antibiotics if bacterial component suspected (doxycycline).",
            "Veterinary visit if cough persists beyond 2 weeks or fever develops.",
        ],
        "medications": [
            "Doxycycline (antibiotic, if prescribed)",
            "Butorphanol or guaifenesin-based cough suppressants",
            "Honey (small amounts) as natural cough soother",
        ],
        "prevention": [
            "Bordetella bronchiseptica vaccination (intranasal or injectable).",
            "Avoid boarding facilities during local outbreaks.",
            "Ensure good ventilation in kennel environments.",
        ],
        "follow_up": "Contact vet if dog develops lethargy, loss of appetite, or productive nasal discharge.",
    },
    "Scrapie": {
        "urgency": "Critical",
        "species": "Sheep & Goats",
        "summary": "A fatal, transmissible spongiform encephalopathy (prion disease) affecting the nervous system of sheep and goats.",
        "immediate_care": [
            "Report suspected cases to veterinary authorities immediately.",
            "Isolate affected animals from the flock.",
            "Do not move animals off the premises without authorization.",
            "Maintain detailed records of all affected and exposed animals.",
        ],
        "treatment": [
            "No treatment or cure — always fatal.",
            "Confirmatory diagnosis via lymphoid tissue biopsy or post-mortem.",
            "Genetic testing (ARR/ARR resistant genotypes) for breeding programs.",
            "National scrapie eradication program compliance required.",
        ],
        "medications": [
            "No effective medications available",
            "Supportive care only for comfort in terminal stages",
        ],
        "prevention": [
            "Selective breeding for scrapie-resistant genotypes (ARR).",
            "Participate in national scrapie flock certification programs.",
            "Avoid importing animals from high-risk flocks.",
            "Proper disposal of carcasses per regulatory guidelines.",
        ],
        "follow_up": "Mandatory flock surveillance and genotyping under national eradication programs.",
    },
    "Swine Influenza": {
        "urgency": "High",
        "species": "Pigs",
        "summary": "A contagious respiratory disease in pigs caused by influenza A viruses, similar to human flu.",
        "immediate_care": [
            "Isolate sick pigs from the rest of the herd.",
            "Improve ventilation and reduce stocking density.",
            "Provide unlimited access to clean water.",
            "Increase room temperature for young piglets showing signs.",
        ],
        "treatment": [
            "Supportive care — most pigs recover in 5–7 days.",
            "Antibiotics for secondary bacterial pneumonia if needed.",
            "Anti-inflammatory medication for high fever.",
            "Ensure sows continue nursing if possible.",
        ],
        "medications": [
            "Aspirin or flunixin for fever (vet-guided dosing)",
            "Tilmicosin or ceftiofur for secondary bacterial infections",
            "Electrolyte solutions in water for dehydrated pigs",
        ],
        "prevention": [
            "Vaccination against prevalent swine influenza strains.",
            "All-in/all-out pig flow management.",
            "Biosecurity: restrict visitor access to barns.",
            "Monitor for new strains through veterinary surveillance.",
        ],
        "follow_up": "Monitor herd for 2 weeks. Report unusual mortality or rapid spread to veterinary authorities.",
    },
}


def get_treatment(disease_name):
    """Return treatment plan for a disease, with a safe fallback."""
    if disease_name in TREATMENT_KB:
        return TREATMENT_KB[disease_name]

    return {
        "urgency": "Medium",
        "species": "General",
        "summary": "Consult a veterinarian for disease-specific treatment guidance.",
        "immediate_care": [
            "Keep the animal calm and comfortable.",
            "Monitor vital signs every 4–6 hours.",
            "Ensure access to fresh water.",
            "Contact a licensed veterinarian promptly.",
        ],
        "treatment": [
            "Professional veterinary examination required.",
            "Diagnostic tests to confirm the condition.",
            "Treatment plan based on confirmed diagnosis.",
        ],
        "medications": ["To be determined by veterinarian after examination"],
        "prevention": ["Regular veterinary check-ups and vaccination programs"],
        "follow_up": "Schedule a veterinary follow-up within 48 hours.",
    }
