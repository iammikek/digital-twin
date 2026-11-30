<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/setqueryalt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::setQueryAlt

Set Query Alternate (q.alt parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::setQueryAlt(string $q)

Set Query Alternate (q.alt parameter)

When the main *q* parameter is not specified or is blank. The *q.alt* parameter is used

# Parameters

`q`  
Query String

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::setQueryAlt` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery();
$dismaxQuery->setQueryAlt('*:*');

?>

   
```

    defType=edismax&q.alt=*:*&q=

       

</div>
