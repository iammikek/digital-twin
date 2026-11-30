<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/removephrasefield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::removePhraseField

Removes a Phrase Field (pf parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::removePhraseField(string $field)

Removes a Phrase Field (pf parameter) that was previously added using SolrDisMaxQuery::addPhraseField

# Parameters

`field`  
Field Name

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::removePhraseField` example

</div>

```
<?php
$dismaxQuery = new SolrDisMaxQuery('lucene');
$dismaxQuery
    ->addPhraseField('first', 3, 1)
    ->addPhraseField('second', 4, 1)
    ->addPhraseField('cat', 55);
echo $dismaxQuery . PHP_EOL;
echo $dismaxQuery->removePhraseField('second');
?>

   
```

    q=lucene&defType=edismax&pf=first~1^3 second~1^4 cat^55
    q=lucene&defType=edismax&pf=first~1^3 cat^55

       

</div>

# See Also

SolrDisMaxQuery::addPhraseField

SolrDisMaxQuery::setPhraseFields
