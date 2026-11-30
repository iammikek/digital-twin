<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-cvt-addr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_cvt_addr

Converts raw data to IP-Address

# Description

    string radius_cvt_addr(string $data)

Converts raw data to IP-Address

# Parameters

`data`  
Input data

# Return Values

Returns the IP-Address.

# Examples

<div class="example">

<div class="title">

`radius_cvt_addr` example

</div>

```
<?php
while ($resa = radius_get_attr($res)) {

    if (!is_array($resa)) {
        printf ("Error getting attribute: %s\n",  radius_strerror($res));
        exit;
    }

    $attr = $resa['attr'];
    $data = $resa['data'];

    switch ($attr) {

    case RADIUS_FRAMED_IP_ADDRESS:
        $ip = radius_cvt_addr($data);
        echo "IP: $ip<br>\n";
        break;

    case RADIUS_FRAMED_IP_NETMASK:
        $mask = radius_cvt_addr($data);
        echo "MASK: $mask<br>\n";
        break;
    }
}
?>

   
```

</div>

# See Also

radius_cvt_int

radius_cvt_string
