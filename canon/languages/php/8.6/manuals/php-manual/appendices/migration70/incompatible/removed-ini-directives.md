<!-- Source: PHP Documentation, php/doc-en, appendices/migration70/incompatible/removed-ini-directives.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

## Removed INI directives

### Removed features

The following INI directives have been removed as their associated features have also been removed:

- `always_populate_raw_post_data`

- `asp_tags`

### `xsl.security_prefs`

The `xsl.security_prefs` directive has been removed. Instead, the XsltProcessor::setSecurityPrefs method should be called to control the security preferences on a per-processor basis.
