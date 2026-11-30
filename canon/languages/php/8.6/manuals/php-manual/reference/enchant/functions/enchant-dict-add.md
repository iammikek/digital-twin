<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-dict-add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_dict_add

Add a word to personal word list

# Description

    void enchant_dict_add(EnchantDictionary $dictionary, string $word)

Add a word to personal word list of the given dictionary.

# Parameters

`word`  
The word to add

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Adding a word to a PWL

</div>

```
<?php

$filename = './my_word_list.pwl';
$word = 'Supercalifragilisticexpialidocious';

$broker = enchant_broker_init();
$dict = enchant_broker_request_pwl_dict($broker, $filename);

enchant_dict_add($dict, $word);

?>

   
```

</div>

# See Also

enchant_broker_request_pwl_dict

enchant_broker_request_dict
