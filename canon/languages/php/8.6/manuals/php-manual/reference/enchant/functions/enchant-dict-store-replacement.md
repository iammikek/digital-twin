<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-dict-store-replacement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_dict_store_replacement

Add a correction for a word

# Description

    void enchant_dict_store_replacement(EnchantDictionary $dictionary, string $misspelled, string $correct)

Add a correction for 'mis' using 'cor'. Notes that you replaced @mis with @cor, so it's possibly more likely that future occurrences of @mis will be replaced with @cor. So it might bump @cor up in the suggestion list.

# Parameters

`misspelled`  
The word to fix

`correct`  
The correct word

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|
