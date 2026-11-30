<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-lob2-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_lob2_size

Get a lob object's size

# Description

    int cubrid_lob2_size(resource $lob_identifier)

The `cubrid_lob2_size` function is used to get the size of a lob object.

# Parameters

`lob_identifier`  
Lob identifier as a result of `cubrid_lob2_new` or get from the result set.

# Return Values

It will return the size of the LOB object when it processes successfully,.

# See Also

cubrid_lob2_read

cubrid_lob2_write

cubrid_lob2_seek

cubrid_lob2_seek64

cubrid_lob2_tell

cubrid_lob2_tell64

cubrid_lob2_size64
