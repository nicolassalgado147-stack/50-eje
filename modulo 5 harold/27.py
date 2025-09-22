class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.seguidos = set()
        self.publicaciones = []

    def seguir(self, otro_usuario):
        if otro_usuario != self:
            self.seguidos.add(otro_usuario)
            print(f"{self.nombre} ahora sigue a {otro_usuario.nombre}")

    def publicar(self, contenido):
        publicacion = Publicacion(self, contenido)
        self.publicaciones.append(publicacion)
        return publicacion

    def mostrar_seguidos(self):
        print(f"{self.nombre} sigue a:")
        for usuario in self.seguidos:
            print(f"- {usuario.nombre}")

class Publicacion:
    def __init__(self, autor, contenido):
        self.autor = autor
        self.contenido = contenido
        self.likes = set()
        self.comentarios = []

    def dar_like(self, usuario):
        self.likes.add(usuario)
        print(f"{usuario.nombre} dio like a la publicación de {self.autor.nombre}")

    def comentar(self, usuario, texto):
        comentario = Comentario(usuario, texto)
        self.comentarios.append(comentario)
        print(f"{usuario.nombre} comentó: {texto}")

    def mostrar_publicacion(self):
        print(f"Publicación de {self.autor.nombre}: {self.contenido}")
        print(f"Likes: {len(self.likes)}")
        for c in self.comentarios:
            print(f" - {c.usuario.nombre}: {c.texto}")

class Comentario:
    def __init__(self, usuario, texto):
        self.usuario = usuario
        self.texto = texto

usuario1 = Usuario("Ana")
usuario2 = Usuario("Luis")

usuario1.seguir(usuario2)
usuario2.seguir(usuario1)

post = usuario1.publicar("Hola mundo en mi primer publicación!")
post.dar_like(usuario2)
post.comentar(usuario2, "¡Muy buen post!")

post.mostrar_publicacion()
usuario1.mostrar_seguidos()
usuario2.mostrar_seguidos()
