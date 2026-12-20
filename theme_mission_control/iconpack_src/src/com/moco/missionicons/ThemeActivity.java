package com.moco.missionicons;
import android.app.Activity; import android.os.Bundle; import android.widget.Toast;
public class ThemeActivity extends Activity {
  @Override protected void onCreate(Bundle b){ super.onCreate(b);
    Toast.makeText(this,"Pack d'icônes Mission Control : choisis-le dans les réglages de ton launcher.",Toast.LENGTH_LONG).show(); finish(); }
}
