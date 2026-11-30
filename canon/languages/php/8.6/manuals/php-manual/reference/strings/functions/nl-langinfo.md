<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/nl-langinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

nl_langinfo

Query language and locale information

# Description

    string nl_langinfo(int $item)

`nl_langinfo` is used to access individual elements of the locale categories. Unlike `localeconv`, which returns all of the elements, `nl_langinfo` allows you to select any specific element.

# Parameters

`item`  
`item` may be an integer value of the element or the constant name of the element. The following is a list of constant names for `item` that may be used and their description. Some of these constants may not be defined or hold no value for certain locales.

<table>
<caption>nl_langinfo Constants</caption>
<thead>
<tr>
<th>Constant</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="2" style="text-align: center;"><em><code>LC_TIME</code> Category Constants</em></td>
</tr>
<tr>
<td><code>ABDAY_(1-7)</code></td>
<td>Abbreviated name of n-th day of the week.</td>
</tr>
<tr>
<td><code>DAY_(1-7)</code></td>
<td>Name of the n-th day of the week (DAY_1 = Sunday).</td>
</tr>
<tr>
<td><code>ABMON_(1-12)</code></td>
<td>Abbreviated name of the n-th month of the year.</td>
</tr>
<tr>
<td><code>MON_(1-12)</code></td>
<td>Name of the n-th month of the year.</td>
</tr>
<tr>
<td><code>AM_STR</code></td>
<td>String for Ante meridian.</td>
</tr>
<tr>
<td><code>PM_STR</code></td>
<td>String for Post meridian.</td>
</tr>
<tr>
<td><code>D_T_FMT</code></td>
<td>String that can be used as the format string for <code>strftime</code> to represent time and date.</td>
</tr>
<tr>
<td><code>D_FMT</code></td>
<td>String that can be used as the format string for <code>strftime</code> to represent date.</td>
</tr>
<tr>
<td><code>T_FMT</code></td>
<td>String that can be used as the format string for <code>strftime</code> to represent time.</td>
</tr>
<tr>
<td><code>T_FMT_AMPM</code></td>
<td>String that can be used as the format string for <code>strftime</code> to represent time in 12-hour format with ante/post meridian.</td>
</tr>
<tr>
<td><code>ERA</code></td>
<td>Alternate era.</td>
</tr>
<tr>
<td><code>ERA_YEAR</code></td>
<td>Year in alternate era format.</td>
</tr>
<tr>
<td><code>ERA_D_T_FMT</code></td>
<td>Date and time in alternate era format (string can be used in <code>strftime</code>).</td>
</tr>
<tr>
<td><code>ERA_D_FMT</code></td>
<td>Date in alternate era format (string can be used in <code>strftime</code>).</td>
</tr>
<tr>
<td><code>ERA_T_FMT</code></td>
<td>Time in alternate era format (string can be used in <code>strftime</code>).</td>
</tr>
<tr>
<td colspan="2" style="text-align: center;"><em><code>LC_MONETARY</code> Category Constants</em></td>
</tr>
<tr>
<td><code>INT_CURR_SYMBOL</code></td>
<td>International currency symbol.</td>
</tr>
<tr>
<td><code>CURRENCY_SYMBOL</code></td>
<td>Local currency symbol.</td>
</tr>
<tr>
<td><code>CRNCYSTR</code></td>
<td>Same value as <code>CURRENCY_SYMBOL</code>.</td>
</tr>
<tr>
<td><code>MON_DECIMAL_POINT</code></td>
<td>Decimal point character.</td>
</tr>
<tr>
<td><code>MON_THOUSANDS_SEP</code></td>
<td>Thousands separator (groups of three digits).</td>
</tr>
<tr>
<td><code>MON_GROUPING</code></td>
<td>Like <code>"grouping"</code> element.</td>
</tr>
<tr>
<td><code>POSITIVE_SIGN</code></td>
<td>Sign for positive values.</td>
</tr>
<tr>
<td><code>NEGATIVE_SIGN</code></td>
<td>Sign for negative values.</td>
</tr>
<tr>
<td><code>INT_FRAC_DIGITS</code></td>
<td>International fractional digits.</td>
</tr>
<tr>
<td><code>FRAC_DIGITS</code></td>
<td>Local fractional digits.</td>
</tr>
<tr>
<td><code>P_CS_PRECEDES</code></td>
<td>Returns 1 if <code>CURRENCY_SYMBOL</code> precedes a positive value.</td>
</tr>
<tr>
<td><code>P_SEP_BY_SPACE</code></td>
<td>Returns 1 if a space separates <code>CURRENCY_SYMBOL</code> from a positive value.</td>
</tr>
<tr>
<td><code>N_CS_PRECEDES</code></td>
<td>Returns 1 if <code>CURRENCY_SYMBOL</code> precedes a negative value.</td>
</tr>
<tr>
<td><code>N_SEP_BY_SPACE</code></td>
<td>Returns 1 if a space separates <code>CURRENCY_SYMBOL</code> from a negative value.</td>
</tr>
<tr>
<td><code>P_SIGN_POSN</code></td>
<td rowspan="2"><ul>
<li><p>Returns 0 if parentheses surround the quantity and <code>CURRENCY_SYMBOL</code>.</p></li>
<li><p>Returns 1 if the sign string precedes the quantity and <code>CURRENCY_SYMBOL</code>.</p></li>
<li><p>Returns 2 if the sign string follows the quantity and <code>CURRENCY_SYMBOL</code>.</p></li>
<li><p>Returns 3 if the sign string immediately precedes the <code>CURRENCY_SYMBOL</code>.</p></li>
<li><p>Returns 4 if the sign string immediately follows the <code>CURRENCY_SYMBOL</code>.</p></li>
</ul></td>
</tr>
<tr>
<td><code>N_SIGN_POSN</code></td>
</tr>
<tr>
<td colspan="2" style="text-align: center;"><em><code>LC_NUMERIC</code> Category Constants</em></td>
</tr>
<tr>
<td><code>DECIMAL_POINT</code></td>
<td>Decimal point character.</td>
</tr>
<tr>
<td><code>RADIXCHAR</code></td>
<td>Same value as <code>DECIMAL_POINT</code>.</td>
</tr>
<tr>
<td><code>THOUSANDS_SEP</code></td>
<td>Separator character for thousands (groups of three digits).</td>
</tr>
<tr>
<td><code>THOUSEP</code></td>
<td>Same value as <code>THOUSANDS_SEP</code>.</td>
</tr>
<tr>
<td><code>GROUPING</code></td>
<td></td>
</tr>
<tr>
<td colspan="2" style="text-align: center;"><em><code>LC_MESSAGES</code> Category Constants</em></td>
</tr>
<tr>
<td><code>YESEXPR</code></td>
<td>Regex string for matching <code>"yes"</code> input.</td>
</tr>
<tr>
<td><code>NOEXPR</code></td>
<td>Regex string for matching <code>"no"</code> input.</td>
</tr>
<tr>
<td><code>YESSTR</code></td>
<td>Output string for <code>"yes"</code>.</td>
</tr>
<tr>
<td><code>NOSTR</code></td>
<td>Output string for <code>"no"</code>.</td>
</tr>
<tr>
<td colspan="2" style="text-align: center;"><em><code>LC_CTYPE</code> Category Constants</em></td>
</tr>
<tr>
<td><code>CODESET</code></td>
<td>Return a string with the name of the character encoding.</td>
</tr>
</tbody>
</table>

# Return Values

Returns the element as a string, or `false` if `item` is not valid.

# Examples

<div class="example">

<div class="title">

`nl_langinfo` example

</div>

```
<?php

var_dump(nl_langinfo(CODESET));
var_dump(nl_langinfo(YESEXPR));
?>

    
```

    string(14) "ANSI_X3.4-1968"
    string(5) "^[yY]"

        

</div>

# Notes

# See Also

`setlocale`, `localeconv`
