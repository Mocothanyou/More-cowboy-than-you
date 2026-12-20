package com.moco.ledicons;
import android.app.Activity; import android.os.Bundle; import android.widget.*; import android.view.*;
import android.content.*; import android.content.pm.*; import android.graphics.Color; import android.graphics.Typeface;
import java.util.*;
public class ThemeActivity extends Activity implements View.OnClickListener {
  private String text; private Button copyBtn;
  @Override protected void onCreate(Bundle b){ super.onCreate(b);
    PackageManager pm=getPackageManager();
    Intent i=new Intent(Intent.ACTION_MAIN); i.addCategory(Intent.CATEGORY_LAUNCHER);
    List<ResolveInfo> list=pm.queryIntentActivities(i,0);
    List<String> lines=new ArrayList<>();
    for(ResolveInfo r:list){ ActivityInfo a=r.activityInfo;
      lines.add(r.loadLabel(pm)+" | "+a.packageName+"/"+a.name); }
    Collections.sort(lines,String.CASE_INSENSITIVE_ORDER);
    StringBuilder sb=new StringBuilder("LED-ICONS APPS ("+lines.size()+")\n");
    for(String s:lines) sb.append(s).append('\n');
    text=sb.toString();
    LinearLayout root=new LinearLayout(this); root.setOrientation(LinearLayout.VERTICAL);
    root.setBackgroundColor(Color.rgb(10,10,12)); root.setPadding(40,120,40,40);
    TextView title=new TextView(this); title.setText("LED Icons\n"+lines.size()+" applis trouvées.\nAppuie sur COPIER puis colle le texte à Claude.");
    title.setTextColor(Color.rgb(255,226,180)); title.setTextSize(18); root.addView(title);
    Button copy=new Button(this); copy.setText("COPIER LA LISTE");
    copy.setOnClickListener(this); copyBtn=copy;
    root.addView(copy);
    Button share=new Button(this); share.setText("PARTAGER");
    share.setOnClickListener(this);
    root.addView(share);
    ScrollView sv=new ScrollView(this); TextView tv=new TextView(this); tv.setText(text); tv.setTextIsSelectable(true);
    tv.setTypeface(Typeface.MONOSPACE); tv.setTextSize(11); tv.setTextColor(Color.rgb(200,180,150)); sv.addView(tv);
    root.addView(sv,new LinearLayout.LayoutParams(-1,-1));
    setContentView(root);
  }

  @Override public void onClick(View v){
    if(v==copyBtn){ ClipboardManager cm=(ClipboardManager)getSystemService(CLIPBOARD_SERVICE);
      cm.setPrimaryClip(ClipData.newPlainText("apps",text)); Toast.makeText(this,"Liste copiée",Toast.LENGTH_SHORT).show(); }
    else { Intent s=new Intent(Intent.ACTION_SEND); s.setType("text/plain"); s.putExtra(Intent.EXTRA_TEXT,text);
      startActivity(Intent.createChooser(s,"Partager la liste")); }
  }
}
