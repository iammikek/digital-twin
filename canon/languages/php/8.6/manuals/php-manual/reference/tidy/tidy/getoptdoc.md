<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/getoptdoc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::getOptDoc

tidy_get_opt_doc

Returns the documentation for the given option name

# Description

    string tidy::getOptDoc(string $option)

    string tidy_get_opt_doc(tidy $tidy, string $option)

`tidy_get_opt_doc` returns the documentation for the given option name.

> [!NOTE]
> You need at least libtidy from 25 April, 2005 for this function be available.

# Parameters

`tidy`  

`option`  
The option name

# Return Values

Returns a string if the option exists and has documentation available, or `false` otherwise.

# Examples

<div class="example">

<div class="title">

Print all options along with their documentation and default value

</div>

```
<?php

$tidy = new tidy;
$config = $tidy->getConfig();

ksort($config);

foreach ($config as $opt => $val) {

    if (!$doc = $tidy->getOptDoc($opt))
        $doc = 'no documentation available!';

    $val = ($tidy->getOpt($opt) === true)  ? 'true'  : $val;
    $val = ($tidy->getOpt($opt) === false) ? 'false' : $val;

    echo "<p><b>$opt</b> (default: '$val')<br />".
         "$doc</p><hr />\n";
}

?>

    
```

</div>

# See Also

`tidy::getConfig`, `tidy::getOpt`
