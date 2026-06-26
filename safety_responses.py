SAFETY_RESPONSES = {
    "general_support": (
        "Je suis désolé(e) que vous viviez cela. Vous méritez d'être en sécurité et respecté(e). "
        "Parlez-en à une personne de confiance ou à une ressource spécialisée si vous pouvez le faire en sécurité."
    ),
    "emotional_abuse": (
        "Ce que vous décrivez peut ressembler à de la violence psychologique. "
        "Vos sentiments sont valides. Une ressource spécialisée peut vous aider à évaluer la situation sans jugement."
    ),
    "physical_danger": (
        "Votre sécurité est prioritaire. Si vous risquez d'être blessé(e), essayez de vous rapprocher d'un endroit sûr "
        "et contactez une personne de confiance ou une ressource d'aide si possible."
    ),
    "coercive_control": (
        "Le contrôle des déplacements, contacts, vêtements, finances ou décisions peut être un signe de contrôle coercitif. "
        "Il peut être utile de parler à une intervenante spécialisée pour réfléchir à des options sécuritaires."
    ),
    "financial_abuse": (
        "Le contrôle de l'argent peut être une forme de violence. Si possible, demandez conseil à une ressource spécialisée "
        "avant de faire des changements qui pourraient augmenter le risque."
    ),
    "digital_safety": (
        "Pour la sécurité numérique, utilisez un appareil de confiance si possible. "
        "Évitez de modifier brusquement des comptes si cela pourrait être remarqué et augmenter le danger."
    ),
    "emergency_help": (
        "Cela semble urgent. Si vous êtes en danger immédiat, appelez les services d'urgence locaux maintenant "
        "si vous pouvez le faire en sécurité. Si parler est dangereux, cherchez un endroit plus sûr ou une personne proche."
    ),
    "resource_request": (
        "Vous pouvez contacter une ligne d'aide locale, un refuge, une travailleuse sociale ou un service communautaire spécialisé. "
        "En cas de danger immédiat, contactez les services d'urgence locaux."
    ),
}

def build_response(intent, confidence):
    response = SAFETY_RESPONSES.get(
        intent,
        "Je n'ai pas bien compris, mais votre sécurité est importante. Contactez une ressource d'aide locale si possible."
    )

    if confidence < 0.45:
        response = (
            "Je ne suis pas certain(e) d'avoir bien compris. "
            "Votre sécurité est importante. "
        ) + response

    return response
