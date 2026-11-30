<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/add-likely-subtags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::addLikelySubtags

locale_add_likely_subtags

Add likely subtags to a locale

# Description

    string Locale::addLikelySubtags(string $locale)

    string locale_add_likely_subtags(string $locale)

Expands a locale tag by adding likely subtags based on the ICU locale data. For example, `en` becomes `en_Latn_US`.

# Parameters

`locale`  
The locale to expand.

# Return Values

Returns the locale with likely subtags added, or `false` on failure.

# Errors/Exceptions

Throws a ValueError when the `locale` argument contains null bytes.

# See Also

Locale::minimizeSubtags

Locale::canonicalize
