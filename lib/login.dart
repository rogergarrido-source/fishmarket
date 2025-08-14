Future<void> login() async {
  // URL de tu API en Azure
  var url = Uri.parse("https://fishmarketserver.database.windows.net");

  // Hacer la petición POST enviando JSON
  var response = await http.post(
    url,
    headers: {"Content-Type": "application/json"},
    body: jsonEncode({
      "username": _usernameController.text,
      "password": _passwordController.text,
    }),
  );

  if (response.statusCode == 200) {
    // Login correcto
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(content: Text("Inicio de sesión exitoso")),
    );
  } else {
    // Error de login
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(content: Text("Error de inicio de sesión")),
    );
  }
}