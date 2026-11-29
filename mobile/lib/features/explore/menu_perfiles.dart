import 'package:material_ui/material_ui.dart';

import 'package:tenerife_lifescore/core/domain/perfil_usuario.dart';

Future<void> mostrarMenuPerfiles(
  BuildContext context, {
  required void Function(PerfilUsuario perfil) onPerfilSeleccionado,
  required VoidCallback onPerfilPorDefecto,
}) {
  return showModalBottomSheet<void>(
    context: context,
    backgroundColor: Colors.transparent,
    isScrollControlled: true,
    builder: (context) {
      return SizedBox(
        height: MediaQuery.of(context).size.height * 0.5,
        child: Material(
          color: Colors.white,
          shape: const RoundedRectangleBorder(
            borderRadius: BorderRadius.vertical(top: Radius.circular(24)),
          ),
          clipBehavior: Clip.antiAlias,
          child: Column(
            children: [
              Container(
                width: 40,
                height: 5,
                margin: const EdgeInsets.only(top: 12, bottom: 20),
                decoration: BoxDecoration(
                  color: Colors.grey[300],
                  borderRadius: BorderRadius.circular(10),
                ),
              ),
              const Text(
                'Elige tu perfil',
                style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold),
              ),
              const SizedBox(height: 8),
              const Padding(
                padding: EdgeInsets.symmetric(horizontal: 20),
                child: Text(
                  'Cargaremos los filtros ideales para ti al instante.',
                  textAlign: TextAlign.center,
                  style: TextStyle(color: Colors.grey, fontSize: 14),
                ),
              ),
              const SizedBox(height: 20),
              ListTile(
                contentPadding: const EdgeInsets.symmetric(
                  horizontal: 25,
                  vertical: 0,
                ),
                leading: const Text('🌍', style: TextStyle(fontSize: 32)),
                title: const Text(
                  'Perfil por defecto',
                  style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
                ),
                subtitle: const Text(
                  'Todos los filtros equilibrados',
                  style: TextStyle(fontSize: 12),
                ),
                trailing: const Icon(
                  Icons.arrow_forward_ios,
                  size: 16,
                  color: Colors.grey,
                ),
                onTap: () {
                  Navigator.pop(context);
                  onPerfilPorDefecto();
                },
              ),
              const Divider(height: 1, indent: 25, endIndent: 25),
              Expanded(
                child: ListView.separated(
                  itemCount: perfilesPredefinidos.length,
                  separatorBuilder: (context, index) =>
                      const Divider(height: 1, indent: 25, endIndent: 25),
                  itemBuilder: (context, index) {
                    final clave = perfilesPredefinidos.keys.elementAt(index);
                    final perfil = perfilesPredefinidos[clave]!;
                    return ListTile(
                      contentPadding: const EdgeInsets.symmetric(
                        horizontal: 25,
                        vertical: 5,
                      ),
                      leading: Text(
                        perfil.icono,
                        style: const TextStyle(fontSize: 32),
                      ),
                      title: Text(
                        perfil.nombre,
                        style: const TextStyle(
                          fontWeight: FontWeight.bold,
                          fontSize: 16,
                        ),
                      ),
                      trailing: const Icon(
                        Icons.arrow_forward_ios,
                        size: 16,
                        color: Colors.grey,
                      ),
                      onTap: () {
                        Navigator.pop(context);
                        onPerfilSeleccionado(perfil);
                      },
                    );
                  },
                ),
              ),
            ],
          ),
        ),
      );
    },
  );
}
