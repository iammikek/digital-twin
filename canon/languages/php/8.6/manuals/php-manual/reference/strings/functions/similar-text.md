<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/similar-text.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

similar_text

Calculate the similarity between two strings

# Description

    int similar_text(string $string1, string $string2, [float $percent = null])

This calculates the similarity between two strings as described in Programming Classics: Implementing the World's Best Algorithms by Oliver (ISBN 0-131-00413-1). Note that this implementation does not use a stack as in Oliver's pseudo code, but recursive calls which may or may not speed up the whole process. Note also that the complexity of this algorithm is O(N\*\*3) where N is the length of the longest string.

# Parameters

`string1`  
The first string.

`string2`  
The second string.

> [!NOTE]
> Swapping the `string1` and `string2` may yield a different result; see the example below.

`percent`  
By passing a reference as third argument, `similar_text` will calculate the similarity in percent, by dividing the result of `similar_text` by the average of the lengths of the given strings times `100`.

# Return Values

Returns the number of matching chars in both strings.

The number of matching characters is calculated by finding the longest first common substring, and then doing this for the prefixes and the suffixes, recursively. The lengths of all found common substrings are added.

# Examples

<div id="similar_text.example.swapping" class="example">

<div class="title">

`similar_text` argument swapping example

</div>

This example shows that swapping the `string1` and `string2` argument may yield different results.

```
<?php
$sim = similar_text('bafoobar', 'barfoo', $perc);
echo "similarity: $sim ($perc %)\n";
$sim = similar_text('barfoo', 'bafoobar', $perc);
echo "similarity: $sim ($perc %)\n";

   
```

    similarity: 5 (71.428571428571 %)
    similarity: 3 (42.857142857143 %)

       

</div>

# See Also

`levenshtein`, `metaphone`, `soundex`
