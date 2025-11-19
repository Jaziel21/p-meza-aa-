from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User

def inicio_publico(request):
    """Vista pública que muestra información de la librería"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    return render(request, 'inicio_publico.html')

def inicio_sesion(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'¡Bienvenido {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
            return redirect('inicio_sesion')
    
    # Si ya está autenticado, redirigir al dashboard
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    return render(request, 'usuarios/inicio_sesion.html')

def registro_usuario(request):
    """Vista para registro de nuevos usuarios (clientes)"""
    if request.method == 'POST':
        try:
            username = request.POST.get('username')
            email = request.POST.get('email')
            password = request.POST.get('password')
            confirm_password = request.POST.get('confirm_password')
            nombre = request.POST.get('nombre')
            apellido = request.POST.get('apellido')
            
            # Validaciones básicas
            if password != confirm_password:
                messages.error(request, 'Las contraseñas no coinciden')
                return redirect('registro_usuario')
            
            if User.objects.filter(username=username).exists():
                messages.error(request, 'El nombre de usuario ya existe')
                return redirect('registro_usuario')
            
            if User.objects.filter(email=email).exists():
                messages.error(request, 'El email ya está registrado')
                return redirect('registro_usuario')
            
            # Crear usuario
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=nombre,
                last_name=apellido
            )
            
            # Crear perfil de usuario (cliente por defecto)
            from app_Libreria.models import PerfilUsuario, Cliente
            PerfilUsuario.objects.create(
                usuario=user,
                tipo_usuario='CLIENTE'
            )
            
            # Crear cliente asociado
            Cliente.objects.create(
                usuario=user,
                nombre=nombre,
                apellido=apellido,
                email=email,
                telefono=request.POST.get('telefono', ''),
                direccion=request.POST.get('direccion', '')
            )
            
            # Iniciar sesión automáticamente
            login(request, user)
            messages.success(request, f'¡Cuenta creada exitosamente! Bienvenido {username}')
            return redirect('dashboard')
            
        except Exception as e:
            messages.error(request, f'Error al crear la cuenta: {str(e)}')
    
    return render(request, 'usuarios/registro.html')

@login_required
def cerrar_sesion(request):
    logout(request)
    messages.success(request, 'Sesión cerrada correctamente')
    return redirect('inicio_publico')

@login_required
def perfil_usuario(request):
    """Vista para editar perfil de usuario"""
    from app_Libreria.models import PerfilUsuario, Cliente
    
    try:
        perfil = PerfilUsuario.objects.get(usuario=request.user)
        cliente = Cliente.objects.get(usuario=request.user)
    except (PerfilUsuario.DoesNotExist, Cliente.DoesNotExist):
        perfil = None
        cliente = None
    
    if request.method == 'POST':
        try:
            # Actualizar usuario
            request.user.first_name = request.POST.get('nombre', '')
            request.user.last_name = request.POST.get('apellido', '')
            request.user.email = request.POST.get('email', '')
            request.user.save()
            
            # Actualizar perfil
            if perfil:
                perfil.telefono = request.POST.get('telefono', '')
                perfil.direccion = request.POST.get('direccion', '')
                perfil.save()
            
            # Actualizar cliente
            if cliente:
                cliente.nombre = request.POST.get('nombre', '')
                cliente.apellido = request.POST.get('apellido', '')
                cliente.email = request.POST.get('email', '')
                cliente.telefono = request.POST.get('telefono', '')
                cliente.direccion = request.POST.get('direccion', '')
                cliente.save()
            
            messages.success(request, 'Perfil actualizado correctamente')
            return redirect('perfil')
            
        except Exception as e:
            messages.error(request, f'Error al actualizar perfil: {str(e)}')
    
    context = {
        'perfil': perfil,
        'cliente': cliente
    }
    return render(request, 'usuarios/perfil.html', context)