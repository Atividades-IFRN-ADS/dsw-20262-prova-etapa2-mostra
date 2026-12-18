from django.core.exceptions import ValidationError


def validar_minimo_palavras(valor):
    quantidade = len(str(valor).split())
    if quantidade < 20:
        raise ValidationError(
            f"O resumo precisa ter pelo menos 20 palavras (informadas: {quantidade})."
        )


def validar_tamanho_arquivo(arquivo):
    limite = 10 * 1024 * 1024
    if arquivo.size > limite:
        raise ValidationError("A imagem deve ter no maximo 10 MB.")

