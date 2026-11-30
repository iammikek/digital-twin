<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-dict-remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_dict_remove

Add a word to the exclusion list and remove it from the personal dictionary

# Description

    void enchant_dict_remove(EnchantDictionary $dictionary, string $word)

Adds a word to the exclusion list of the given dictionary, preventing it from being accepted as correctly spelled. If the word was previously added to the personal dictionary, it is also removed from there.

# Parameters

`word`  
The word to exclude.

# Return Values

# Errors/Exceptions

# See Also

enchant_dict_add

enchant_dict_remove_from_session

enchant_dict_is_added
