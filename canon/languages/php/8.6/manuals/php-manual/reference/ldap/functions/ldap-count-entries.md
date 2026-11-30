<!-- Source: PHP Documentation, php/doc-en, reference/ldap/functions/ldap-count-entries.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ldap_count_entries

Count the number of entries in a search

# Description

    int ldap_count_entries(LDAP\Connection $ldap, LDAP\Result $result)

Returns the number of entries stored in the result of previous search operations.

# Parameters

`ldap`  

`result`  

# Return Values

Returns the number of entries in the result, or `-1` on error.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div id="ldap-count-entries.example.basic" class="example">

<div class="title">

`ldap_count_entries` example

</div>

Retrieve number of entries in the result.

```
     
     // $ds is a valid LDAP\Connection instance for a directory server

     $dn        = 'ou=example,dc=org';
     $filter    = '(|(sn=Doe*)(givenname=John*))';
     $justthese = array('ou', 'sn', 'givenname', 'mail');

     $sr = ldap_search($ds, $dn, $filter, $justthese);

     var_dump(ldap_count_entries($ds, $sr));
     
    
```

         
         int(1)
         
        

</div>
