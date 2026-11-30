<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fgetss.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fgetss

Gets line from file pointer and strip HTML tags

# Description

    string fgetss(resource $handle, [int $length], [string $allowable_tags])

Identical to `fgets`, except that `fgetss` attempts to strip any NUL bytes, HTML and PHP tags from the text it reads. The function retains the parsing state from call to call, and as such is not equivalent to calling `strip_tags` on the return value of `fgets`.

# Parameters

`handle`  

`length`  
Length of the data to be retrieved.

`allowable_tags`  
You can use the optional third parameter to specify tags which should not be stripped. See `strip_tags` for details regarding `allowable_tags`.

# Return Values

Returns a string of up to `length` - 1 bytes read from the file pointed to by `handle`, with all HTML and PHP code stripped.

If an error occurs, returns `false`.

# Examples

<div class="example">

<div class="title">

Reading a PHP file line-by-line

</div>

```
<?php
$str = <<<EOD
<html><body>
 <p>Welcome! Today is the <?php echo(date('jS')); ?> of <?= date('F'); ?>.</p>
</body></html>
Text outside of the HTML block.
EOD;
file_put_contents('sample.php', $str);

$handle = @fopen("sample.php", "r");
if ($handle) {
    while (!feof($handle)) {
        $buffer = fgetss($handle, 4096);
        echo $buffer;
    }
    fclose($handle);
}
?>

    
```

     Welcome! Today is the  of .

    Text outside of the HTML block.

        

</div>

# Notes

# See Also

`fgets`, `fopen`, `popen`, `fsockopen`, `strip_tags`, SplFileObject::fgetss, The [string.strip_tags](#filters.string.strip_tags) filter
