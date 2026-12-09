import 'package:flutter/material.dart';

import 'screens/route_screen.dart';

void main() => runApp(const ProgramApp());

class ProgramApp extends StatelessWidget {
  const ProgramApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'ProgramApp',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        colorSchemeSeed: Colors.indigo,
        brightness: Brightness.light,
      ),
      darkTheme: ThemeData(
        useMaterial3: true,
        colorSchemeSeed: Colors.indigo,
        brightness: Brightness.dark,
      ),
      home: const RouteScreen(),
    );
  }
}
