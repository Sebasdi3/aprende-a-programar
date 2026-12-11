import 'package:flutter/material.dart';

import '../theme.dart';
import 'code_block.dart';

/// Muestra la teoría de una lección. Formato del texto:
///  - Párrafos separados por una línea en blanco.
///  - `código` entre acentos graves se dibuja como código en línea.
///  - Un bloque entre ``` y ``` se dibuja como panel de código.
class TheoryView extends StatelessWidget {
  final String text;

  const TheoryView(this.text, {super.key});

  @override
  Widget build(BuildContext context) {
    final children = <Widget>[];
    final parts = text.split('```');
    for (var i = 0; i < parts.length; i++) {
      if (i.isOdd) {
        children.add(CodeBlock(parts[i].replaceAll(RegExp(r'^\n+|\n+$'), '')));
      } else {
        for (final paragraph in parts[i].split('\n\n')) {
          final t = paragraph.trim();
          if (t.isNotEmpty) children.add(_paragraph(context, t));
        }
      }
    }
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        for (var i = 0; i < children.length; i++) ...[
          if (i > 0) const SizedBox(height: 14),
          children[i],
        ],
      ],
    );
  }

  Widget _paragraph(BuildContext context, String text) {
    final base = Theme.of(context).textTheme.bodyLarge?.copyWith(height: 1.6);
    final pieces = text.split('`');
    return Text.rich(
      TextSpan(
        style: base,
        children: [
          for (var i = 0; i < pieces.length; i++)
            if (i.isOdd)
              TextSpan(
                text: pieces[i],
                style: kMono.copyWith(
                  color: AppColors.code,
                  fontWeight: FontWeight.w600,
                  backgroundColor: AppColors.panel,
                ),
              )
            else
              TextSpan(text: pieces[i]),
        ],
      ),
    );
  }
}
