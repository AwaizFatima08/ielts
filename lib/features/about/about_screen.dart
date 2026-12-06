import 'dart:async';

import 'package:english_test_simulator/app.dart';
import 'package:english_test_simulator/features/about/more_apps.dart';
import 'package:english_test_simulator/ui/theme.dart';
import 'package:flutter/material.dart';
import 'package:url_launcher/url_launcher.dart';

/// App info, site links, Rate this app and related HomiLabs apps.
class AboutScreen extends StatelessWidget {
  const AboutScreen({super.key});

  static const _site = 'https://ielts.homilabs.org';

  void _open(String url) => unawaited(launchUrl(Uri.parse(url)));

  @override
  Widget build(BuildContext context) {
    final l10n = context.l10n;
    return Scaffold(
      appBar: AppBar(title: Text(l10n.about)),
      body: ListView(
        padding: const EdgeInsetsDirectional.all(AppSpacing.md),
        children: [
          Text(l10n.appTitle, style: Theme.of(context).textTheme.titleLarge),
          Text(l10n.version),
          const SizedBox(height: AppSpacing.md),
          Text(l10n.disclaimer),
          const SizedBox(height: AppSpacing.md),
          ListTile(title: Text(l10n.website), onTap: () => _open(_site)),
          ListTile(title: Text(l10n.privacy), onTap: () => _open('$_site/privacy.html')),
          ListTile(title: Text(l10n.terms), onTap: () => _open('$_site/terms.html')),
          ListTile(title: Text(l10n.contact)),
          ListTile(
            title: Text(l10n.rateApp),
            onTap: () => _open(playLink('com.homilabs.englishtest')),
          ),
          const SizedBox(height: AppSpacing.md),
          Text(l10n.moreFromHomiLabs, style: Theme.of(context).textTheme.titleMedium),
          for (final app in moreApps)
            ListTile(
              title: Text(app.name),
              trailing: const Icon(Icons.open_in_new),
              onTap: () => _open(playLink(app.package)),
            ),
        ],
      ),
    );
  }
}
