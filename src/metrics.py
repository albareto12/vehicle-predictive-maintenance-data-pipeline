def compute_metrics(result):

    total_fallos = result["fallo_maquina"].value_counts().get("SI", 0)
    total_predichos = result["prediccion_fallo"].value_counts().get("SI", 0)

    coincidencias = result[
        (result["fallo_maquina"] == "SI") &
        (result["prediccion_fallo"] == "SI")
    ]

    precision = len(coincidencias) / total_predichos if total_predichos else 0
    recall = len(coincidencias) / total_fallos if total_fallos else 0

    return precision, recall