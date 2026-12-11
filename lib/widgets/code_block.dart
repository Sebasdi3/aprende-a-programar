import 'package:flutter/material.dart';

import '../theme.dart';

/// Estilo de texto para código.
TextStyle codeStyle({Color color = AppColors.text, double size = 14}) =>
    kMono.copyWith(
      fontWeight: FontWeight.w500,
      fontSize: size,
      height: 1.7,
      color: color,
    );

/// Panel con código (o una salida de consola). Hace scroll horizontal si una
/// línea es muy larga.
class CodeBlock extends StatelessWidget {
  final String code;
  final Color background;

  const CodeBlock(this.code, {super.key, this.background = AppColors.panel});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: background,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: AppColors.border),
      ),
      child: SingleChildScrollView(
        scrollDirection: Axis.horizontal,
        child: Text(code, style: codeStyle()),
      ),
    );
  }
}
