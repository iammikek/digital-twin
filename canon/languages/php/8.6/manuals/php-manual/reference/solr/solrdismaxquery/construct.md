<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::\_\_construct

Class Constructor

# Description

public

SolrDisMaxQuery::\_\_construct

string

q

Class constructor initializes the object and sets the q parameter if passed

# Parameters

`q`  
Search Query (q parameter)

# Return Values

# Errors/Exceptions

Emits `SolrIllegalArgumentException` in case of an invalid parameter was passed.

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::__construct` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery('lucene');
echo $dismaxQuery;

?>

   
```

    q=lucene&defType=edismax

       

</div>
