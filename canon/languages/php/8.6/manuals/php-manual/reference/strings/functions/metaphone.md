<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/metaphone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

metaphone

Calculate the metaphone key of a string

# Description

    string metaphone(string $string, [int $max_phonemes = 0])

Calculates the metaphone key of `string`.

Similar to `soundex` metaphone creates the same key for similar sounding words. It's more accurate than `soundex` as it knows the basic rules of English pronunciation. The metaphone generated keys are of variable length.

Metaphone was developed by Lawrence Philips \<lphilips at verity dot com\>. It is described in \["Practical Algorithms for Programmers", Binstock & Rex, Addison Wesley, 1995\].

# Parameters

`string`  
The input string.

`max_phonemes`  
This parameter restricts the returned metaphone key to `max_phonemes` *characters* in length. However, the resulting phonemes are always transcribed completely, so the resulting string length may be slightly longer than `max_phonemes`. The default value of `0` means no restriction.

# Return Values

Returns the metaphone key as a string.

# Changelog

| Version | Description                               |
|---------|-------------------------------------------|
| 8.0.0   | The function returned `false` on failure. |

# Examples

<div id="metaphone.example.basic" class="example">

<div class="title">

`metaphone` basic example

</div>

```
<?php
var_dump(metaphone('programming'));
var_dump(metaphone('programmer'));
?>

    
```

    string(7) "PRKRMNK"
    string(6) "PRKRMR"

        

</div>

<div id="metaphone.example.phonemes" class="example">

<div class="title">

Using the `max_phonemes` parameter

</div>

```
<?php
var_dump(metaphone('programming', 5));
var_dump(metaphone('programmer', 5));
?>

    
```

    string(5) "PRKRM"
    string(5) "PRKRM"

        

</div>

<div id="metaphone.example.phonemes-overlong" class="example">

<div class="title">

Using the `max_phonemes` parameter

</div>

In this example, `metaphone` is advised to produce a string of five characters, but that would require to split the final phoneme (`'x'` is supposed to be transcribed to `'KS'`), so the function returns a string with six characters.

```
<?php
var_dump(metaphone('Asterix', 5));
?>

    
```

    string(6) "ASTRKS"

        

</div>

# See Also

`levenshtein`, `similar_text`, `soundex`
