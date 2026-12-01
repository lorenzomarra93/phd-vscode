## Video Tutorials

[https://ambisonics.ch/](https://ambisonics.ch/)

## OSC Snippets
The following tables contains a collection of frequently used code snippets for OSC In/Out definitions.

### OSC In
<table>
<tr>
<th> Title </th> 
<th> OSC-Message </th>
<th> JS-Code </th>
<th> Description </th>
</tr>

<tr>
<td> Iannix </td>
<td>

```
ci1:/cursor {cf,2} {} {} {} {} {x} {y} {z}
```

</td>
<td>
</td>
<td>

Reads X/Y/Z coordinates from the Iannix cursor message. This example filters for cursor *2* and applies the coordinates to the source *1*.

</td>

<tr>
<td>
Iannix (JS)
</td>
<td>

```
/cursor
```

</td>
<td>

```
// demo that parses Iannix cursor messages using JS

i = 2;          // hard coded channel index
c = s.arg(1);   // cursor index from iannix, used for filtering

if(c==2)
{
    x = s.arg(6);   // X is taken from the 6th argument
    y = s.arg(7);   // Y is taken from the 7th argument
    z = s.arg(8);   // Z is taken from the 8th argument
    s.setXYZ(i, x, y, z);   // finally set the new position
}
```

</td>
<td>

This example does the same as above, using JS, but applies the coordinates to source *2*.

</td>
</tr>
