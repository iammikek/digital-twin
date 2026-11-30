<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/decbin.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

decbin

Decimal to binary

# Description

    string decbin(int $num)

Returns a string containing a binary representation of the given `num` argument.

# Parameters

`num`  
Decimal value to convert

<table>
<caption>Range of inputs on 32-bit machines</caption>
<thead>
<tr>
<th>positive <code>num</code></th>
<th>negative <code>num</code></th>
<th>return value</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td></td>
<td>0</td>
</tr>
<tr>
<td>1</td>
<td></td>
<td>1</td>
</tr>
<tr>
<td>2</td>
<td></td>
<td>10</td>
</tr>
<tr>
<td colspan="3">... normal progression ...</td>
</tr>
<tr>
<td>2147483646</td>
<td></td>
<td>1111111111111111111111111111110</td>
</tr>
<tr>
<td>2147483647 (largest signed integer)</td>
<td></td>
<td>1111111111111111111111111111111 (31 1's)</td>
</tr>
<tr>
<td>2147483648</td>
<td>-2147483648</td>
<td>10000000000000000000000000000000</td>
</tr>
<tr>
<td colspan="3">... normal progression ...</td>
</tr>
<tr>
<td>4294967294</td>
<td>-2</td>
<td>11111111111111111111111111111110</td>
</tr>
<tr>
<td>4294967295 (largest unsigned integer)</td>
<td>-1</td>
<td>11111111111111111111111111111111 (32 1's)</td>
</tr>
</tbody>
</table>

<table>
<caption>Range of inputs on 64-bit machines</caption>
<thead>
<tr>
<th>positive <code>num</code></th>
<th>negative <code>num</code></th>
<th>return value</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td></td>
<td>0</td>
</tr>
<tr>
<td>1</td>
<td></td>
<td>1</td>
</tr>
<tr>
<td>2</td>
<td></td>
<td>10</td>
</tr>
<tr>
<td colspan="3">... normal progression ...</td>
</tr>
<tr>
<td>9223372036854775806</td>
<td></td>
<td>111111111111111111111111111111111111111111111111111111111111110</td>
</tr>
<tr>
<td>9223372036854775807 (largest signed integer)</td>
<td></td>
<td>111111111111111111111111111111111111111111111111111111111111111 (63 1's)</td>
</tr>
<tr>
<td></td>
<td>-9223372036854775808</td>
<td>1000000000000000000000000000000000000000000000000000000000000000</td>
</tr>
<tr>
<td colspan="3">... normal progression ...</td>
</tr>
<tr>
<td></td>
<td>-2</td>
<td>1111111111111111111111111111111111111111111111111111111111111110</td>
</tr>
<tr>
<td></td>
<td>-1</td>
<td>1111111111111111111111111111111111111111111111111111111111111111 (64 1's)</td>
</tr>
</tbody>
</table>

# Return Values

Binary string representation of `num`

# Examples

<div class="example">

<div class="title">

`decbin` example

</div>

```
<?php
echo decbin(12) . "\n";
echo decbin(26);
?>

    
```

    1100
    11010

        

</div>

# See Also

`bindec`, `decoct`, `dechex`, `base_convert`, `printf`, using `%b`, `%032b` or `%064b` as the format, `sprintf`, using `%b`, `%032b` or `%064b` as the format
