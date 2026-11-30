<!-- Source: PHP Documentation, php/doc-en, reference/solr/functions/solr-get-version.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

solr_get_version

Returns the current version of the Apache Solr extension

# Description

    string solr_get_version()

This function returns the current version of the extension as a string.

# Parameters

# Return Values

It returns a string on success and `false` on failure.

# Errors/Exceptions

This function throws no errors or exceptions.

# Examples

<div class="example">

<div class="title">

`solr_get_version` example

</div>

```
<?php

$solr_version = solr_get_version();

print $solr_version;

?>

    
```

    0.9.6

        

</div>

# See Also

`SolrUtils::getSolrVersion`
