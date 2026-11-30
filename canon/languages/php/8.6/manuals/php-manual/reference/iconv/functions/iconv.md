<!-- Source: PHP Documentation, php/doc-en, reference/iconv/functions/iconv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

iconv

Convert a string from one character encoding to another

# Description

    string iconv(string $from_encoding, string $to_encoding, string $string)

Converts `string` from `from_encoding` to `to_encoding`.

# Parameters

`from_encoding`  
The current encoding used to interpret `string`.

`to_encoding`  
The desired encoding of the result.

Appending `//TRANSLIT` to `to_encoding` requests transliteration: characters that cannot be represented in the target encoding may be approximated by one or more similar characters. Appending `//IGNORE` requests that characters which cannot be represented in the target encoding be discarded. Some implementations also support `//NON_IDENTICAL_DISCARD` to discard valid input characters that have no identical representation in the target encoding.

> [!CAUTION]
> Whether these suffixes are supported and how they behave depend on the system's iconv implementation (see `ICONV_IMPL`). Without a supported suffix, unrepresentable characters may cause the conversion to fail with an `E_NOTICE` and return `false`, or may be handled differently by the implementation.

`string`  
The `string` to be converted.

# Return Values

Returns the converted string,.

# Examples

<div class="example">

<div class="title">

`iconv` example

</div>

```
<?php
$text = "This is the Euro symbol '€'.";

echo 'Original : ', $text, PHP_EOL;
echo 'TRANSLIT : ', iconv("UTF-8", "ISO-8859-1//TRANSLIT", $text), PHP_EOL;
echo 'IGNORE   : ', iconv("UTF-8", "ISO-8859-1//IGNORE", $text), PHP_EOL;
echo 'Plain    : ', iconv("UTF-8", "ISO-8859-1", $text), PHP_EOL;

?>

    
```

    Original : This is the Euro symbol '€'.
    TRANSLIT : This is the Euro symbol 'EUR'.
    IGNORE   : This is the Euro symbol ''.
    Plain    :
    Notice: iconv(): Detected an illegal character in input string in .\iconv-example.php on line 7

        

</div>

# Notes

> [!NOTE]
> The supported source and target encodings and their interpretation depend on the installed iconv implementation. If the implementation rejects the requested encoding or conversion, `false` is returned.

# See Also

`mb_convert_encoding`, UConverter::transcode
