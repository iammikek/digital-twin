<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/addphrasefield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::addPhraseField

Adds a Phrase Field (pf parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::addPhraseField(string $field, string $boost, [string $slop])

Adds a Phrase Field (pf parameter)

# Parameters

`field`  
field name

`boost`  

`slop`  

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::addPhraseField` example

</div>

```
<?php
$dismaxQuery = new SolrDisMaxQuery("lucene");
$dismaxQuery
    ->addPhraseField('cat', 3, 1)
    ->addPhraseField('third', 4, 2)
    ->addPhraseField('source', 55)
;
echo $dismaxQuery;
?>

   
```

    q=lucene&defType=edismax&pf=cat~1^3 third~2^4 source^55

       

</div>

# See Also

SolrDisMaxQuery::removePhraseField

SolrDisMaxQuery::setPhraseFields
