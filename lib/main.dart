import 'package:flutter/material.dart';

import 'screens/route_screen.dart';
import 'theme.dart';

void main() => runApp(const ProgramApp());

class ProgramApp extends StatelessWidget {
  const ProgramApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'ProgramApp',
      debugShowCheckedModeBanner: false,
      theme: buildAppTheme(),
      home: const RouteScreen(),
    );
  }
}
