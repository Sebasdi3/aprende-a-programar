import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../data/models.dart';
import '../data/progress_store.dart';
import '../theme.dart';
import 'lesson_screen.dart';

/// Mapa de un curso (como el de Duolingo): las lecciones forman un camino en
/// zigzag, agrupado en bloques. Una lección se abre solo si la anterior está
/// aprobada.
class CourseScreen extends StatefulWidget {
  final Course course;

  const CourseScreen({super.key, required this.course});

  @override
  State<CourseScreen> createState() => _CourseScreenState();
}

class _CourseScreenState extends State<CourseScreen> {
  Set<String> _completed = {};
  final _scroll = ScrollController();
  bool _centered = false;

  @override
  void initState() {
    super.initState();
    _refresh();
  }

  @override
  void dispose() {
    _scroll.dispose();
    super.dispose();
  }

  Future<void> _refresh() async {
    final done = await ProgressStore().loadCompleted();
    if (!mounted) return;
    setState(() => _completed = done);
    if (!_centered) {
      _centered = true;
      WidgetsBinding.instance.addPostFrameCallback((_) => _scrollToCurrent());
    }
  }

  List<_Item> _items() {
    final c = widget.course;
    final items = <_Item>[];
    for (var i = 0; i < c.lessons.length; i++) {
      final title = c.sections[i];
      if (title != null) items.add(_Item.header(title));
      items.add(_Item.lesson(i));
    }
    return items;
  }

  /// Lleva la vista a la lección actual al abrir el mapa.
  void _scrollToCurrent() {
    if (!_scroll.hasClients) return;
    final items = _items();
    final lessons = widget.course.lessons;
    var current = 0;
    for (var i = 0; i < lessons.length; i++) {
      if (!_completed.contains(lessons[i].id)) {
        current = i;
        break;
      }
      current = i;
    }
    var offset = 0.0;
    for (final it in items) {
      if (it.lesson == current) break;
      offset += it.lesson == null ? _headerHeight : _nodeHeight;
    }
    final max = _scroll.position.maxScrollExtent;
    _scroll.jumpTo((offset - 140).clamp(0, max).toDouble());
  }

  Future<void> _open(Lesson lesson) async {
    await Navigator.of(context).push(
      MaterialPageRoute(builder: (_) => LessonScreen(lesson: lesson)),
    );
    _refresh();
  }

  @override
  Widget build(BuildContext context) {
    final lessons = widget.course.lessons;
    final items = _items();
    return Scaffold(
      appBar: AppBar(title: Text(widget.course.name)),
      body: ListView.builder(
        controller: _scroll,
        padding: const EdgeInsets.fromLTRB(16, 8, 16, 48),
        itemCount: items.length,
        itemBuilder: (context, k) {
          final it = items[k];
          if (it.lesson == null) return _SectionHeader(title: it.title!);
          final i = it.lesson!;
          final lesson = lessons[i];
          final done = _completed.contains(lesson.id);
          final unlocked = i == 0 || _completed.contains(lessons[i - 1].id);
          return _Node(
            number: i + 1,
            lesson: lesson,
            done: done,
            current: unlocked && !done,
            locked: !unlocked,
            x: _xFor(i),
            onTap: () {
              if (!unlocked) {
                ScaffoldMessenger.of(context).showSnackBar(
                  const SnackBar(
                    content: Text('Aprueba la lección anterior para abrir esta'),
                  ),
                );
                return;
              }
              _open(lesson);
            },
          );
        },
      ),
    );
  }
}

const _headerHeight = 72.0;
const _nodeHeight = 132.0;

/// Posición horizontal del nodo: -1 (izquierda) a 1 (derecha).
double _xFor(int i) => math.sin(i * math.pi / 3) * 0.62;

class _Item {
  final String? title;
  final int? lesson;
  const _Item.header(this.title) : lesson = null;
  const _Item.lesson(this.lesson) : title = null;
}

class _SectionHeader extends StatelessWidget {
  final String title;
  const _SectionHeader({required this.title});

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      height: _headerHeight,
      child: Row(
        children: [
          const Expanded(child: Divider(color: AppColors.border)),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 12),
            child: Text(
              title.toUpperCase(),
              style: const TextStyle(
                color: AppColors.muted,
                fontWeight: FontWeight.w700,
                fontSize: 12,
                letterSpacing: 1.2,
              ),
            ),
          ),
          const Expanded(child: Divider(color: AppColors.border)),
        ],
      ),
    );
  }
}

class _Node extends StatelessWidget {
  final int number;
  final Lesson lesson;
  final bool done;
  final bool current;
  final bool locked;
  final double x;
  final VoidCallback onTap;

  const _Node({
    required this.number,
    required this.lesson,
    required this.done,
    required this.current,
    required this.locked,
    required this.x,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    final size = current ? 76.0 : 64.0;
    final Color fill;
    final Widget icon;
    if (done) {
      fill = AppColors.accent;
      icon = const Icon(Icons.check, size: 30, color: AppColors.onAccent);
    } else if (locked) {
      fill = AppColors.panel;
      icon = const Icon(Icons.lock_outline, size: 24, color: AppColors.muted);
    } else {
      fill = AppColors.accentSoft;
      icon = Text(
        '$number',
        style: kMono.copyWith(color: AppColors.accent, fontSize: 24),
      );
    }

    return SizedBox(
      height: _nodeHeight,
      child: Stack(
        children: [
          Align(
            alignment: Alignment(x, 0),
            child: Semantics(
              button: true,
              label: 'Lección $number: ${lesson.title}',
              child: InkWell(
                customBorder: const CircleBorder(),
                onTap: onTap,
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    if (current)
                      Container(
                        margin: const EdgeInsets.only(bottom: 6),
                        padding: const EdgeInsets.symmetric(
                          horizontal: 10,
                          vertical: 3,
                        ),
                        decoration: BoxDecoration(
                          color: AppColors.accent,
                          borderRadius: BorderRadius.circular(8),
                        ),
                        child: const Text(
                          'EMPEZAR',
                          style: TextStyle(
                            color: AppColors.onAccent,
                            fontWeight: FontWeight.w800,
                            fontSize: 11,
                          ),
                        ),
                      ),
                    Container(
                      width: size,
                      height: size,
                      alignment: Alignment.center,
                      decoration: BoxDecoration(
                        color: fill,
                        shape: BoxShape.circle,
                        border: Border.all(
                          color: locked ? AppColors.border : AppColors.accent,
                          width: current ? 3 : 2,
                        ),
                      ),
                      child: icon,
                    ),
                    const SizedBox(height: 6),
                    SizedBox(
                      width: 150,
                      child: Text(
                        lesson.title,
                        textAlign: TextAlign.center,
                        maxLines: 2,
                        overflow: TextOverflow.ellipsis,
                        style: TextStyle(
                          fontSize: 12.5,
                          fontWeight: FontWeight.w600,
                          color: locked ? AppColors.muted : AppColors.text,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
