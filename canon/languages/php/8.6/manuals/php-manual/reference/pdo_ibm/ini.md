<!-- Source: PHP Documentation, php/doc-en, reference/pdo_ibm/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [pdo_ibm.i5_dbcs_alloc](#ini.pdo-ibm.i5-dbcs-alloc) | "0" | `INI_SYSTEM` | Added in PDO_IBM 1.5.0 |
| [pdo_ibm.i5_override_ccsid](#ini.pdo-ibm.i5-override-ccsid) | "0" | `INI_SYSTEM` | Added in PDO_IBM 1.5.0 |

PDO_IBM Configuration Options

`pdo_ibm.i5_dbcs_alloc` `int`  
This options affects the internal buffer allocation strategy on IBM i. By default, this option is 0. When this option is set, buffers are allocated with a much larger size, in case the database is misleading about character size when converting between encodings. This option uses six times as much memory for buffers (to account for the largest possible UTF-8 sequences), but may be needed if truncated data is returned.

- 0 - Minimum size buffers are allocated.

- 1 - Larger size buffers are allocated.

`pdo_ibm.i5_override_ccsid` `int`  
The ASCII CCSID to use for conversion from EBCDIC on IBM i. Setting this to 1208 will use UTF-8. By default, this is 0, which will select the default ASCII job CCSID.

To learn more about CCSIDs on IBM i, consult the [IBM documentation](https://www.ibm.com/docs/en/i/7.5?topic=information-ccsid-reference).
