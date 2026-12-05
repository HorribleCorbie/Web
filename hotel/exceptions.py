from rest_framework.views import exception_handler

statusMessages = {
    'not_authenticated': 'Учетные данные не были предоставлены.',
    'authentication_failed': 'Неверные учетные данные.',
    'permission_denied': 'У вас нет прав для выполнения этого действия.',
    'not_found': 'Страница или объект не найдены.',
    'method_not_allowed': 'Метод не разрешен.',
    'throttled': 'Слишком много запросов. Попробуйте позже.',
    'unique': 'Такой никнейм уже занят',
}

def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is not None:
        if isinstance(response.data, dict):
            for key in response.data:
                if hasattr(response.data[key], 'code' ):
                    code = response.data[key].code
                elif  hasattr(response.data[key][0], 'code' ):
                    code = response.data[key][0].code
            if code in statusMessages:
                response.data['detail'] = statusMessages[code]
  
    return response

