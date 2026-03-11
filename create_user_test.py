import data
import sender_stand_request

def get_user_body(first_name):
    current_body = data.user_body.copy()
    current_body["first_name"] = first_name
    return current_body

def positive_assert(first_name): #cuerpo prueba 1 y 2
    user_body = get_user_body(first_name)
    user_response = sender_stand_request.post_new_user(user_body)
    assert user_response.status_code == 201
    assert user_response.json()["authToken"] != ""
    print("\nstatus code", user_response.status_code)
    print("authToken", user_response.json()["authToken"])
    users_table_response = sender_stand_request.get_users_table()
    str_user = user_body["firstName"] + "," + user_body["phone"] + "," \
               + user_body["address"] + ",,," + user_response.json()["authToken"]
    assert users_table_response.text.count(str_user) == 1
def test_create_user_2_letter_in_first_name_get_success_response():#prueba 1
    positive_assert("Aa")

def test_create_user_15_letter_in_first_name_get_success_response():#prueba 2
    positive_assert("Aaaaaaaaaaaaaaa")

def negative_assert_symbol(first_name):#cuerpo prueba 3, 4, 5, 6, 7
    user_body = get_user_body(first_name)
    response = sender_stand_request.post_new_user(user_body)
    assert response.status_code == 400
    assert response.json()["code"] == 400
    assert response.json()["message"] == "El nombre que ingresaste es incorrecto. "\
                                         "Los nombres solo pueden contener caracteres latinos, "\
                                         "los nombres deben tener al menos 2 caracteres y no más de 15 caracteres."
def test_create_user_1_letter_in_first_name_get_error_response():#prueba 3
    negative_assert_symbol("A")

def test_create_user_16_letter_in_first_name_get_error_response():#prueba 4
    negative_assert_symbol("Aaaaaaaaaaaaaaaa")

def test_create_user_has_space_in_first_name_get_error_response():#prueba 5
    negative_assert_symbol("A Aaa")

def test_create_user_has_special_symbol_in_first_name_get_error_response():#prueba 6
    negative_assert_symbol("\"№%@\",")

def test_create_user_has_number_in_first_name_get_error_response():#prueba 7
    negative_assert_symbol("123")

def negative_assert_no_firstname(user_body):#cuerpo prueba 8 y 9
    response = sender_stand_request.post_new_user(user_body)
    assert response.status_code == 400
    assert response.json()["code"] == 400
    assert response.json()["message"] == "No se han aprobado todos los parámetros requeridos"

def test_create_user_no_first_name_get_error_response():#prueba 8
    user_body = data.user_body.copy()
    user_body.pop("firstName")
    negative_assert_no_firstname(user_body)

def test_create_user_empty_first_name_get_error_response():#prueba 9
    user_body = get_user_body("")
    negative_assert_no_firstname(user_body)

def test_create_user_number_type_first_name_get_error_response():#prueba 10
    user_body = get_user_body(12)
    response = sender_stand_request.post_new_user(user_body)
    assert response.status_code == 400