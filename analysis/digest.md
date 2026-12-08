# Digest fonctionnel NoraH V2 (formules de comportement uniquement)

## Ecran de Démarrage  (1 contrôles)
  [screen] OnVisible: =ClearCollect(colPôles, 'Liste des pôles');
ClearCollect(colSites, 'Liste des sites');
ClearCollect(colBU,'Helora - Business Units');
ClearCollect(colPhase,'Helora - Phases');
ClearCollect(colTypeDocs,'Helora - Types de documents');
ClearCollect(colDiscAndTechniques,'Helora - Disciplines et Techniqu
- Image4 <Image@2.2.3> Image==Logo | OnSelect==Navigate(Scr_Select,ScreenTransition.CoverRight)

## SCR_chargement Data Base  (9 contrôles)
  [screen] OnVisible: =Set(loading,Blank());
ClearCollect(
    alldata,
    Filter('HEL-ISE',Item_ID <= 2000),
    Filter('HEL-ISE',Item_ID > 2000 && Item_ID <= 4000),
    Filter('HEL-ISE',Item_ID > 4000 && Item_ID <= 6000),
    Filter('HEL-ISE',Item_ID > 6000 && Item_ID <= 8000),
    Filter('HEL-ISE',Item_ID > 8000 && I
- Spinner2 <Spinner@1.4.6> Visible==Not(loading)
- Cont_Titre_4 <GroupContainer@1.5.0> 
  - Image1_8 <Image@2.2.3> Image==Helora
  - Label1_1 <Label@2.5.1> Text=="Inventory Site Exploitation"
  - Label2_5 <Label@2.5.1> Text=="NoraH"
- LB_LOAD <Label@2.5.1> Text==If(IsBlank(loading),"Base de données en cours de chargement","Base de données chargée")
- Icon7 <Classic/Icon@2.5.0> OnSelect==Navigate(Scr_Home,ScreenTransition.CoverRight) | Visible==loading
- Label1_2 <Label@2.5.1> Text=="Inventory Site Exploitation"
- Label1_3 <Label@2.5.1> Text=="Helo-ise"

## Scr_BioTech_Choix  (19 contrôles)
- ScreenContainer3_3 <GroupContainer@1.5.0> 
  - HeaderContainer4_5 <GroupContainer@1.5.0> 
    - Image7_4 <Image@2.2.3> Image=='HELORA_logo+baseline_neg' | OnSelect==Navigate(Scr_Intendance,ScreenTransition.UnCoverRight)
    - TextCanvas6_8 <Text@0.0.51> Text==
    - TextCanvas6_9 <Text@0.0.51> Text=="Nora"
    - Image6_4 <Image@2.2.3> Image==HELORA_logo_sigle_neg
  - MainContainer3_3 <GroupContainer@1.5.0> 
    - Container31_3 <GroupContainer@1.5.0> 
      - ImageContainer31_3 <GroupContainer@1.5.0> 
        - Image31_3 <Image@2.2.3> Image=='computer-and-people-svgrepo-com'
      - TitleContainer31_3 <GroupContainer@1.5.0> 
        - FeatureItemButton31_3 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | Text=="Reporting"
        - DescriptionText31_3 <Text@0.0.51> Text=="Survey | En construction"
    - Container41_3 <GroupContainer@1.5.0> 
      - ImageContainer41_3 <GroupContainer@1.5.0> 
        - Image41_3 <Image@2.2.3> Image=='listing-svgrepo-com' | OnSelect==Navigate(Scr_Entretien_Encodage,ScreenTransition.CoverRight)
      - TitleContainer41_3 <GroupContainer@1.5.0> 
        - FeatureItemButton41_3 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate(Scr_Entretien_Encodage,ScreenTransition.CoverRight) | Text=="Encodage"
        - DescriptionText41_3 <Text@0.0.51> Text=="Parc Machine"

## Scr_Constat  (21 contrôles)
  [screen] OnVisible: =Set(var_Edit,false);ClearCollect(Mes_Plateau,Helora_BU);Reset(Dropdown_Pole_3);Reset(Dropdown_Site_3);Reset(Dropdown_Bloc_3);Reset(Dropdown_Etage_3);
- ScreenContainer7_3 <GroupContainer@1.5.0> 
  - Container13_3 <GroupContainer@1.5.0> 
    - Icon9_3 <Classic/Icon@2.5.0> OnSelect==Set(ViewPdf,false);Set(My_Site,"");Set(My_Bloc,"");Set(My_Pole,"");Navigate('Scr_Entretien choix',ScreenTransition.UnCoverRight)
    - Ic_Annuler_3 <Classic/Icon@2.5.0> OnSelect==Set(My_Level,"");
Set(My_Bloc,"");
Set(My_Site,"");
Set(My_Pole,"");

Reset(Dropdown_Pole_3);
Reset(Dropdown_Site_3);
Reset(Dropdown_Bloc_3);
Reset(Dropdown_Etage_3);
Set(ViewPdf,false);
Navigate(Scr_Constat,ScreenTransition.Cover)
    - Dropdown_Etage_3 <DropDown@0.0.45> Items==["Travaux","Incivilité"] | OnChange==Set(My_Level,Self.Selected.Value)
    - Dropdown_Pole_3 <DropDown@0.0.45> Items==Distinct(colPôles,Description) | OnChange==
UpdateContext({ varPole: GetCodeDuPôle(Self.Selected.Value)});Reset(G_room)

//Set(My_Pole;LookUp('Liste des pôles';Description=Self.Selected.Value).Titre);;Set(My_Site;Blank());;ResetForm(F_Room)
    - Dropdown_Site_3 <DropDown@0.0.45> Items==//If(My_Pole="";[""];Distinct(Filter('Liste des sites';Pôle.Value=My_Pole);'nom complèt'))

    Distinct(Filter(colSites, Pôle.Value = varPole),'nom complèt') | OnChange==//Set(My_Site;LookUp('Liste des sites';'nom complèt'=Self.Selected.Value).Title);;ResetForm(F_Room)
UpdateContext({ varSite: GetCodeDuSite(Self.Selected.Value) });Reset(G_room)
    - Dropdown_Bloc_3 <DropDown@0.0.45> Items==//If(IsBlank(My_Site);[""];Distinct(Filter(Mes_Plateau;Site=My_Site);Bloc))
Distinct(Filter(colBU, Site = varSite),Bloc) | OnChange==//Set(My_Bloc;Self.Selected.Value)
UpdateContext({ varBloc: Self.Selected.Value });Reset(G_room)
    - Dropdown_Etage_5 <DropDown@0.0.45> Items==Distinct(Filter(colBU,Site=varSite && Bloc=varBloc),Etage) | OnChange==//Set(My_Level;Self.Selected.Value)
UpdateContext({ varEtage: Self.Selected.Value })
  - Cont_Table_3 <GroupContainer@1.5.0> 
    - Gallery5 <Gallery@2.15.0> Items==Sort(Filter('Remarques Entretien',StartsWith(Site,varSite),StartsWith(BU,varBloc&"/"&varEtage),StartsWith('Type de remarques',Dropdown_Etage_3.Selected.Value)),Date,SortOrder.Descending)
//Filter('HEL-ISE';BU=varSite&"/"&varBloc&"/"&varEtage)
      - Image9 <Image@2.2.3> Image==ThisItem.Preuve_Photo | OnSelect==Select(Parent)
      - Title7 <Label@2.5.1> OnSelect==Select(Parent) | Text=="constat n° :" & ThisItem.Titre
      - Subtitle5 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Titre
      - Body2 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Date
      - Separator6 <Rectangle@2.3.0> OnSelect==Select(Parent)
      - Rectangle7 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
      - Avatar1 <Avatar@1.0.40> Image==ThisItem.'Créé par'.Picture
      - Body2_1 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Agent(e) constatateur(trice) : " &ThisItem.'Créé par'.DisplayName
      - Body2_2 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Modifié
- Ic_Cancel_3 <Classic/Icon@2.5.0> OnSelect==Set(var_Edit,false) | Visible==If(ViewPdf=true,false,var_Edit)

## Scr_Creation_Bulk  (82 contrôles)
  [screen] Fill: =App.Theme.Colors.PrimaryForeground
- HeaderContainer4_6 <GroupContainer@1.5.0> 
  - Image7_5 <Image@2.2.3> Image=='HELORA_logo+baseline_neg'
  - TextCanvas6_10 <Text@0.0.51> Text=="Importer"
  - TextCanvas6_11 <Text@0.0.51> Text=="Nora"
  - Image6_10 <Image@2.2.3> Image==HELORA_logo_sigle_neg
- Icon8_1 <Classic/Icon@2.5.0> OnSelect==Navigate(Scr_Select,ScreenTransition.UnCoverRight)
- ButtonCanvas6_2 <Button@0.0.45> OnSelect==Launch("https://helorabe.sharepoint.com/:x:/r/sites/masterplan/_layouts/15/Doc.aspx?sourcedoc=%7BD399EACB-277C-49D6-A75B-0116EA2F2BDB%7D&file=Helo-Ise.xlsx") | Text=="Ouvrir Excel"
- ButtonCanvas6_3 <Button@0.0.45> OnSelect==Set(loading,Blank());
ClearCollect(
    MonImport,
    Filter(T_Import_PwApps,Value(Value(Item_Id)) <= 2000),
    Filter(T_Import_PwApps,Value(Item_Id) > 2000 && Value(Item_Id) <= 4000),
    Filter(T_Import_PwApps,Value(Item_Id) > 4000 && Value(Item_Id) <= 60 | Text=="Load"
- ButtonCanvas4_1 <Button@0.0.45> OnSelect==ClearCollect(ma_liste_des_Site,'Liste des sites');
ClearCollect(ma_liste_des_orojets,'Liste des projets');
Set(statut,"En cours");

ForAll(
 
 MonImport As CurrentElement, // Vérification des valeurs valides

 Patch(
 TETRIS,
 Defaults(TETRIS), // U | Text=="Créer"
- T_Titre_4 <Text@0.0.51> Text=="Numéro Projet :"
- DropdownCanvas1_1 <DropDown@0.0.45> Items==Distinct('Liste des projets',Nom) | OnChange==
  - Value1 <DropDownDataField@1.5.0> 
  - Description1 <DropDownDataField@1.5.0> 
  - Project_ID1 <DropDownDataField@1.5.0> 
  - NumFM1 <DropDownDataField@1.5.0> 
  - Statut1 <DropDownDataField@1.5.0> 
  - Site1 <DropDownDataField@1.5.0> 
  - Site: Lieu_dit1 <DropDownDataField@1.5.0> 
  - Site: Code Site1 <DropDownDataField@1.5.0> 
  - Site: rue1 <DropDownDataField@1.5.0> 
  - Site: ville1 <DropDownDataField@1.5.0> 
  - Site: pays1 <DropDownDataField@1.5.0> 
  - Site: CP1 <DropDownDataField@1.5.0> 
  - Site: nom complèt1 <DropDownDataField@1.5.0> 
  - Project Idea Team1 <DropDownDataField@1.5.0> 
  - Project Design Team1 <DropDownDataField@1.5.0> 
  - Project Programmation Team1 <DropDownDataField@1.5.0> 
  - Project Build Team1 <DropDownDataField@1.5.0> 
  - Début1 <DropDownDataField@1.5.0> 
  - Fin1 <DropDownDataField@1.5.0> 
  - Montant initial1 <DropDownDataField@1.5.0> 
  - Montant Final1 <DropDownDataField@1.5.0> 
  - Pièces jointes1 <DropDownDataField@1.5.0> 
- Container6_3 <GroupContainer@1.5.0> 
  - TT1_56 <Text@0.0.51> Text=="Titre"
  - TT1_57 <Text@0.0.51> Text=="Pôle"
  - TT1_58 <Text@0.0.51> Text=="Site"
  - TT1_59 <Text@0.0.51> Text=="Bloc"
  - TT1_60 <Text@0.0.51> Text=="LvL"
  - TT1_61 <Text@0.0.51> Text=="Nom du local"
  - TT1_62 <Text@0.0.51> Text=="Service"
  - TT1_63 <Text@0.0.51> Text=="Dpt"
  - TT1_64 <Text@0.0.51> Text=="BU"
  - TT1_65 <Text@0.0.51> Text=="S(m²)"
  - TT1_66 <Text@0.0.51> Text=="P(m)"
  - TT1_67 <Text@0.0.51> Text=="Hsfp"
  - TT1_68 <Text@0.0.51> Text=="EI"
  - TT1_69 <Text@0.0.51> Text=="EL"
  - TT1_70 <Text@0.0.51> Text=="Type de sol"
  - TT1_71 <Text@0.0.51> Text=="Type de sol"
  - TT1_72 <Text@0.0.51> Text=="Type de local"
  - TT1_73 <Text@0.0.51> Text=="Amiante"
  - TT1_74 <Text@0.0.51> Text=="Actif"
  - TT1_75 <Text@0.0.51> Text=="#"
- G_import_1 <Gallery@2.15.0> Items==MonImport
  - T_Titre_5 <Text@0.0.51> Text==ThisItem.Titre
  - T_Pole_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Pôle),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).Pôle,
    ThisItem.Pôle
)
  - T_site_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Site),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).Site,
    ThisItem.Site
)
  - T_bloc_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Bloc),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).Bloc,
    ThisItem.Bloc
)
  - T_Etage_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Etage),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).Etage,
    ThisItem.Etage
)
  - T_numéro_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Numéro),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).Numéro,
    ThisItem.Numéro
)
  - T_Existe_1 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Existe?'),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).'Existe?',
    ThisItem.'Existe?'
)
  - T_Nom_du_local_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Nom local'),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).'Nom local',
    ThisItem.'Nom local'
)
  - NewQR <Image@2.2.3> Image=="https://quickchart.io/qr?text=" & EncodeUrl(T_Titre_5.Text) | OnSelect==Select(Parent)
  - T_Nom_Service_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Service),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).Service,
    ThisItem.Service
)
  - Helora_BU_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.BU),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).BU,
    ThisItem.BU
)
  - T_Depart_3 <Text@0.0.51> Text==ThisItem.'Nom du Département'
  - T_peri_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Périmètre),
    Text(First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).Périmètre),
    Text(ThisItem.Périmètre)
)
  - T_Hspf_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Hauteur Sous plafond'),
    Text(
        First(
            Filter(
                'HEL-ISE',
                StartsWith(
                    Titre,
                    T_Titre_5.Text
                )
            )
        ).'Haut
  - T_surface_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Surface),
    Text(First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).Surface),
    Text(ThisItem.Surface)
)
  - T_RF_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Degré de protection incendie'),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).'Degré de protection incendie'.Value,
    ThisItem.'Degré de protection incendie'
)
  - T_PROT_EL_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Degré de protection électrique'),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).'Degré de protection électrique'.Value,
    ThisItem.'Degré de protection électrique'
)
  - T_Type_sol_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Type de Sol'),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).'Type de Sol'.Value,
    ThisItem.'Type de Sol'
)
  - T_Type_Local_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Type de local'),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).'Type de local'.Value,
    ThisItem.'Type de local'
)
  - T_Amiante_3 <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Amiante),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre_5.Text))).Amiante.Value,
    ThisItem.Amiante
)
  - TextCanvas3 <Text@0.0.51> Text==LookUp('Liste des sites',Title=ThisItem.Site,'Numero Site')
  - TextCanvas3_1 <Text@0.0.51> Text==ThisItem.Item_Id
  - TextCanvas3_2 <Text@0.0.51> Text==ThisItem.NbFaut
  - TextCanvas3_3 <Text@0.0.51> Text==ThisItem.NbLit
- TextCanvas1 <Text@0.0.51> Text==
- TextCanvas1_1 <Text@0.0.51> Text==statut
- ButtonCanvas6_4 <Button@0.0.45> OnSelect==ClearCollect(ma_liste_des_Site,'Liste des sites');
ClearCollect(ma_liste_des_orojets,'Liste des projets');
Clear(Test);

ForAll(
 
 MonImport As CurrentElement, // Vérification des valeurs valides

Collect(Test, // Utiliser les valeurs par défaut pour | Text=="collect"

## Scr_Doc_Mngt  (133 contrôles)
  [screen] OnVisible: =Reset(Dropdown_Pole_4);
Reset(Dropdown_Site_4);
Reset(Dropdown_Bloc_4);
Reset(Dropdown_Etage_4);
Reset(Dropdown_Phase);
Reset(Dropdown_Type_Doc);
Reset(Dropdown_Discipline);
Reset(Dropdown_Technique);
Reset(Dropdown_projet);
UpdateContext({varEditIndice: false});
UpdateContext({varEdit: false});
If
- ScreenContainer7_4 <GroupContainer@1.5.0> 
  - cont_Header <GroupContainer@1.5.0> 
    - Icon9_4 <Classic/Icon@2.5.0> OnSelect==Set(ViewPdf,false);Set(My_Site,"");Set(My_Bloc,"");Set(My_Pole,"");Navigate(Scr_SIPP_Main,ScreenTransition.UnCoverRight)
    - Dropdown_Pole_4 <DropDown@0.0.45> Items==Distinct(colPôles,Description) | OnChange==
UpdateContext({ varPole: GetCodeDuPôle(Self.Selected.Value)});

//Set(My_Pole;LookUp('Liste des pôles';Description=Self.Selected.Value).Titre);;Set(My_Site;Blank());;ResetForm(F_Room)
    - Dropdown_Site_4 <DropDown@0.0.45> Items==//If(My_Pole="";[""];Distinct(Filter('Liste des sites';Pôle.Value=My_Pole);'nom complèt'))

    Distinct(Filter(colSites, Pôle.Value = varPole),'nom complèt') | OnChange==//Set(My_Site;LookUp('Liste des sites';'nom complèt'=Self.Selected.Value).Title);;ResetForm(F_Room)
UpdateContext({ varSite: GetCodeDuSite(Self.Selected.Value) });
    - Dropdown_Bloc_4 <DropDown@0.0.45> Items==//If(IsBlank(My_Site);[""];Distinct(Filter(Mes_Plateau;Site=My_Site);Bloc))
Distinct(Filter(colBU, Site = varSite),Bloc) | OnChange==//Set(My_Bloc;Self.Selected.Value)
UpdateContext({ varBloc: Self.Selected.Value });
    - Dropdown_Etage_4 <DropDown@0.0.45> Items==Distinct(Filter(colBU,Site=varSite && Bloc=varBloc),Etage) | OnChange==//Set(My_Level;Self.Selected.Value)
UpdateContext({ varEtage: Self.Selected.Value })
    - Dropdown_Discipline <DropDown@0.0.45> Items==Distinct(colDiscAndTechniques,Discipline) | OnChange==
UpdateContext({ varDiscipline: GetDiscipline(Self.Selected.Value)});

//Set(My_Pole;LookUp('Liste des pôles';Description=Self.Selected.Value).Titre);;Set(My_Site;Blank());;ResetForm(F_Room)
    - Dropdown_Technique <DropDown@0.0.45> AccessibleLabel== | Items==
Distinct(
   Filter(colDiscAndTechniques,
       Trigramme_Discipline = varDiscipline
   ),
   Technique
) | OnChange==
UpdateContext({ varTechnique: GetTechnique(Self.Selected.Value)});
    - Dropdown_Phase <DropDown@0.0.45> AccessibleLabel== | Items==Choices([@'Helora - Document Management System'].Phase)
//Distinct(colPhase;Description) | OnChange==UpdateContext({ varPhase: GetBIMPhase(Self.Selected.Value)});
    - Dropdown_Type_Doc <DropDown@0.0.45> AccessibleLabel== | Items==Choices([@'Helora - Document Management System'].'Type de doc') | OnChange==
UpdateContext({ varTypeDocs: GetTypeDocs(Self.Selected.Value)});

//Set(My_Pole;LookUp('Liste des pôles';Description=Self.Selected.Value).Titre);;Set(My_Site;Blank());;ResetForm(F_Room)
    - Hint_Pole <Text@0.0.51> Text=="Selectionnez un Pôle
" | Visible==IsBlank(Dropdown_Pole_4.Selected.Value)
    - Hint_Site <Text@0.0.51> Text=="Sélectionnez un Site
" | Visible==IsBlank(Dropdown_Site_4.Selected.Value)
    - Hint_Site_1 <Text@0.0.51> Text=="Sélectionnez un Bloc
" | Visible==IsBlank(Dropdown_Bloc_4.Selected.Value)
    - Hint_Site_2 <Text@0.0.51> Text=="Sélectionnez un Etage
" | Visible==IsBlank(Dropdown_Etage_4.Selected.Value)
    - Hint_Phase <Text@0.0.51> Text=="Selectionnez une Phase
" | Visible==IsBlank(Dropdown_Phase.Selected.Value)
    - Hint_Phase_1 <Text@0.0.51> Text=="Selectionnez une type de document
" | Visible==IsBlank(Dropdown_Type_Doc.Selected.Value)
    - Hint_Discipline <Text@0.0.51> Text=="Selectionnez une Discipline
" | Visible==IsBlank(Dropdown_Discipline.Selected.Value)
    - Hint_Technique <Text@0.0.51> Text=="Selectionnez une Technique
" | Visible==IsBlank(Dropdown_Technique.Selected.Value)
    - Dropdown_projet <DropDown@0.0.45> Items==//If(My_Pole="";[""];Distinct(Filter('Liste des sites';Pôle.Value=My_Pole);'nom complèt'))

Choices([@'Helora - Document Management System'].Dossier) | OnChange==//Set(My_Site;LookUp('Liste des sites';'nom complèt'=Self.Selected.Value).Title);;ResetForm(F_Room)
UpdateContext({ varProj: Self.Selected.Value });
      - Value3 <DropDownDataField@1.5.0> 
    - Hint_Projet <Text@0.0.51> Text=="Sélectionnez un Projet
" | Visible==IsBlank(Dropdown_projet.Selected.Value)
    - Icon9_9 <Classic/Icon@2.5.0> OnSelect==Reset(Dropdown_Pole_4);
Reset(Dropdown_Site_4);
Reset(Dropdown_Bloc_4);
Reset(Dropdown_Etage_4);
Reset(Dropdown_Phase);
Reset(Dropdown_Type_Doc);
Reset(Dropdown_Discipline);
Reset(Dropdown_Technique);
Reset(Dropdown_projet);

UpdateContext({varPole: Blank()})
    - Icon9_12 <Classic/Icon@2.5.0> OnSelect==//On garde le document sélectionné
UpdateContext(
    {
        ctx_DocumentLookup: {
            Id: GalDocs.Selected.ID,
            Value: GalDocs.Selected.Titre// ou .Title selon ta colonne SharePoint
        }
    }
);
// 2. Récupère les indices existant | Visible==varMode
  - Cont_Table_4 <GroupContainer@1.5.0> Visible==If(varEditIndice,false,!varEdit)
    - GalDocs <Gallery@2.15.0> Items==Filter(
 'Helora - Document Management System',
 
 IsBlank(varPole) || 'BU: Pôle'.Value = varPole,
 IsBlank(varSite) || 'BU: Site'.Value = varSite,
 IsBlank(varBloc) || 'BU: Bloc'.Value = varBloc,
 IsBlank(varEtage) || 'BU: Etage'.Value = varEtage,
 Is | OnSelect==Set(varSelectedItem, ThisItem);
ResetForm(Form3)
      - Title19 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'Type de doc'.Value &" " &ThisItem.'Techniques et discipline: Discipline'.Value & " - " & ThisItem.'Techniques et discipline: Technique'.Value & " | " & LookUp('Liste des sites',Title = ThisItem.'BU: Site'.Value,'nom complèt') & " Bloc " & ThisItem.'
      - Subtitle13 <Label@2.5.1> OnSelect==Select(Parent) | Text==Substitute(ThisItem.Titre,ThisItem.Dossier.Value & "-","")
      - NextArrow9 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==Select(Parent) | Tooltip=="Afficher les détails de l'élément" | Visible==false
      - Separator13 <Rectangle@2.3.0> OnSelect==Select(Parent)
      - Rectangle13 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
      - Icon9_11 <Classic/Icon@2.5.0> OnSelect==UpdateContext({varEdit: false});UpdateContext({varEditIndice: true});Select(Parent);
//On garde le document sélectionné
UpdateContext(
    {
        ctx_DocumentLookup: {
            Id: GalDocs.Selected.ID,
            Value: GalDocs.Selected.Titre// ou .Tit | Visible==varMode
    - GalVersions <Gallery@2.15.0> Items==//Switch(mode;"Version";Sort(Filter('Helora - Documents Indice Management';Document.Value = GalDocs.Selected.Titre);IndiceNum;SortOrder.Descending);"Vues";Last(Filter('Helora - Documents Indice Management';Document.Value = GalDocs.Selected.Titre)).'Pièces joi | Visible==If(mode = "Vues",false,true)
      - Image19 <Image@2.2.3> Image=="https://helorabe.sharepoint.com/_layouts/15/getpreview.ashx?path=" & EncodeUrl(First(ThisItem.'Pièces jointes').AbsoluteUri)
//If(mode = "Vues"; "https://helorabe.sharepoint.com/_layouts/15/getpreview.ashx?path=" & ThisItem.AbsoluteUri;"https://helorabe.shar | OnSelect==Launch(EncodeUrl(First(ThisItem.'Pièces jointes').AbsoluteUri))
      - Overlay2 <Rectangle@2.3.0> OnSelect==Select(Parent)
      - Title18 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Indice
      - Subtitle12 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'Date Indice'
      - Subtitle12_1 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Description
    - Toggle1 <Toggle@1.1.5> Visible==varMode
    - TextCanvas2 <Text@0.0.51> Text=="Versions" | Visible==varMode
    - GalVues_1 <Gallery@2.15.0> Items==//Switch(mode;"Version";Sort(Filter('Helora - Documents Indice Management';Document.Value = GalDocs.Selected.Titre);IndiceNum;SortOrder.Descending);"Vues";Last(Filter('Helora - Documents Indice Management';Document.Value = GalDocs.Selected.Titre)).'Pièces joi | Visible==If(mode = "Vues",true,false)
      - Image19_1 <Image@2.2.3> Image=="https://helorabe.sharepoint.com/_layouts/15/getpreview.ashx?path=" & ThisItem.AbsoluteUri | OnSelect==//Launch(EncodeUrl(First(ThisItem.'Pièces jointes').AbsoluteUri))
//Launch(ThisItem.Value)
Download(ThisItem.AbsoluteUri)
//-siteurl--/_layouts/download.aspx?sourceurl= ---siteurl-----Folder path----


//Launch(
    //"https://helorabe.sharepoint.com/_layouts
      - Overlay2_1 <Rectangle@2.3.0> OnSelect==Select(Parent)
      - Title18_1 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Indice " & Last(Filter('Helora - Documents Indice Management',Document.Value = GalDocs.Selected.Titre)).Indice
      - Subtitle12_2 <Label@2.5.1> OnSelect==Select(Parent) | Text==Last(Filter('Helora - Documents Indice Management',Document.Value = GalDocs.Selected.Titre)).'Date Indice'
      - Subtitle12_4 <Label@2.5.1> OnSelect==Select(Parent) | Text==Substitute("Vue " & Right(ThisItem.DisplayName,6),".pdf","")
    - ButtonCanvas7 <Button@0.0.45> OnSelect==ClearCollect(templist, GalVues_1.AllItems);
ForAll(templist,Launch(ThisRecord.AbsoluteUri,{},LaunchTarget.New)) | Text=="Ouvrir tout"
  - Container_Plans <GroupContainer@1.5.0> Visible==varEdit
    - Form2 <Form@2.4.4> DataSource=='Helora - Document Management System' | DefaultMode==FormMode.New | OnFailure==Notify("❌ Erreur lors de la soumission : " & Form2.Error, NotificationType.Error) | OnSuccess==Notify("✅ Document ajouté avec succès veuillez créer un Indice", NotificationType.Success);UpdateContext({varEdit: !varEdit});
      - Titre_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Titre | Update==DataCardValue3.Value
        - DataCardKey3 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue3 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==varProj &"-"&varPhase&"-"&varPole&"-"&varTypeDocs&"-"&varDiscipline&"-"&varTechnique&"-"&varSite&"-"&varBloc&"-"&varEtage
        - ErrorMessage1 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible1 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Phase_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Phase | Update==DataCardValue4.Selected
        - DataCardKey4 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue4 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==Dropdown_Phase.Selected | DisplayMode==Parent.DisplayMode | Items==Choices([@'Helora - Document Management System'].Phase)
        - ErrorMessage2 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible2 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Type de doc_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Type de doc' | Update==DataCardValue5.Selected
        - DataCardKey5 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue5 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==Dropdown_Type_Doc.Selected | DisplayMode==Parent.DisplayMode | Items==Choices([@'Helora - Document Management System'].'Type de doc')
        - ErrorMessage3 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible3 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Techniques et discipline_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Techniques et discipline' | Update==DataCardValue6.Selected
        - DataCardKey6 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue6 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems=={
  Id: LookUp('Helora - Disciplines et Techniques',Titre = varDiscipline & "-" & varTechnique).ID,
  Value: varDiscipline & "-" & varTechnique
}

//[varDiscipline & "-" & varTechnique] | DisplayMode==Parent.DisplayMode | Items==//[varDiscipline & "-" & varTechnique]
Choices([@'Helora - Document Management System'].'Techniques et discipline')
        - ErrorMessage4 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible4 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - BU_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.BU | Update==DataCardValue7.Selected
        - DataCardKey7 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue7 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==
{
  Id: LookUp('Helora - Business Units',Title = varSite&"/"& varBloc& "/" & varEtage).ID,
  Value: varSite&"/"& varBloc& "/" & varEtage
}

//[varSite&"/"& varBloc& "/" & varEtage] | DisplayMode==Parent.DisplayMode | Items==Choices([@'Helora - Document Management System'].BU)
        - ErrorMessage5 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible5 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Dossier_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Dossier | Update==DataCardValue8.Selected
        - DataCardKey8 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue8 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==Dropdown_projet.Selected | DisplayMode==Parent.DisplayMode | Items==Choices([@'Helora - Document Management System'].Dossier)
          - Value2 <ComboBoxDataField@1.5.0> 
        - ErrorMessage6 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible6 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Numéro_du_local_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Numéro_du_local | Update==DataCardValue10.Value
        - DataCardKey10 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue10 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
        - ErrorMessage8 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible8 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
    - ButtonCanvas1 <Button@0.0.45> DisplayMode==
If(
 IsBlank(varProj) || varProj = "" ||
 IsBlank(varPhase) || varPhase = "" ||
 IsBlank(varPole) || varPole = "" ||
 IsBlank(varTypeDocs) || varTypeDocs = "" ||
 IsBlank(varDiscipline) || varDiscipline = "" ||
 IsBlank(varTechnique) || varTechnique = | OnSelect==SubmitForm(Form2);ResetForm(Form4);UpdateContext({varEditIndice: true}); | Text=="Créer"
    - TextCanvas14_1 <Text@0.0.51> Text==//ctx_NextIndice
If(Form4.Valid, "✅ Formulaire valide", "❌ Formulaire invalide") | Visible==varEditIndice
    - ButtonCanvas2 <Button@0.0.45> OnSelect==Select(Icon9_9) | Text=="Annuler"
  - Cont_Indices <GroupContainer@1.5.0> Visible==varEditIndice
    - Form4 <Form@2.4.4> DataSource=='Helora - Documents Indice Management' | DefaultMode==FormMode.New | OnFailure==Notify("❌ Erreur lors de la soumission : " & Form4.Error, NotificationType.Error) | OnSuccess==Notify("✅ Indice ajouté avec succès", NotificationType.Success);UpdateContext({varEdit:false});UpdateContext({varEditIndice:false});Reset(GalDocs)
      - Titre_DataCard4 <TypedDataCard@1.0.8> Default==If(IsBlank(GalDocs.Selected.Titre),Form2.LastSubmit.Titre,GalDocs.Selected.Titre) | Update==DataCardValue16.Value
        - DataCardKey16 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue16 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==If(!IsBlank(Form2.LastSubmit),
Form2.LastSubmit.Titre,GalDocs.Selected.Titre)
//ctx_DocumentLookup.Value
        - ErrorMessage14 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible14 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Indice_DataCard2 <TypedDataCard@1.0.8> Default==ctx_NextIndice | Update==DataCardValue17.Value
        - DataCardKey17 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue17 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==ctx_NextIndice
        - ErrorMessage15 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible15 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Document_DataCard2 <TypedDataCard@1.0.8> Default==ThisItem.Document | Update==DataCardValue20.Selected
        - DataCardKey20 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue20 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==If(
    !IsBlank(Form2.LastSubmit),
    [ { Id: Form2.LastSubmit.ID, Value: Form2.LastSubmit.Titre } ],
    [ { Id: GalDocs.Selected.ID, Value: GalDocs.Selected.Titre } ]
) | DisplayMode==Parent.DisplayMode | Items==

Choices([@'Helora - Documents Indice Management'].Document)
          - Value5 <ComboBoxDataField@1.5.0> 
        - ErrorMessage18 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible18 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Est_le_dernier_DataCard2 <TypedDataCard@1.0.8> Default==ThisItem.Est_le_dernier | Update==DataCardValue21.Checked
        - DataCardKey21 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue21 <Toggle@1.1.5> AccessibleLabel==If(Parent.Required, Substitute("{0}. Obligatoire.", "{0}", Parent.DisplayName), Parent.DisplayName) | DisplayMode==DisplayMode.View
        - ErrorMessage19 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible19 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Pièces jointes_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Pièces jointes' | Update==DataCardValue23.Attachments
        - DataCardKey23 <Label@2.5.1> Text==Parent.DisplayName
        - DataCardValue23 <Attachments@2.3.0> DisplayMode==Parent.DisplayMode | Items==Parent.Default | Tooltip==Parent.DisplayName
        - ErrorMessage40 <Label@2.5.1> Text==Parent.Error | Visible==Parent.DisplayMode=DisplayMode.Edit
        - StarVisible40 <Label@2.5.1> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - IndiceNum_DataCard1 <TypedDataCard@1.0.8> Default==ctx_NextIndiceNum | Update==DataCardValue9.Value
        - DataCardKey9 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue9 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==ctx_NextIndiceNum
        - ErrorMessage7 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible7 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Date Indice_DataCard2 <TypedDataCard@1.0.8> Default==ThisItem.'Date Indice' | Update==DataCardValue18.Value
        - DataCardKey18 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue18 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Text(Now(),"yyyy-mm-dd")
        - ErrorMessage16 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible16 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Description_DataCard2 <TypedDataCard@1.0.8> Default==ThisItem.Description | Update==DataCardValue19.Value
        - DataCardKey19 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue19 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
        - ErrorMessage17 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible17 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
    - ButtonCanvas3 <Button@0.0.45> OnSelect==UpdateIf('Helora - Documents Indice Management',Document.Value = DataCardValue20.Selected.Value,{Est_le_dernier:false});SubmitForm(Form4) | Text=="Créer"
    - ButtonCanvas3_1 <Button@0.0.45> OnSelect==

Select(Icon9_9) | Text=="Annuler"

## Scr_Entretien_Encodage  (41 contrôles)
  [screen] OnVisible: =Set(var_Edit,false);ClearCollect(Mes_Plateau,Helora_BU);Reset(Dropdown_Pole_2);Reset(Dropdown_Site_2);Reset(Dropdown_Bloc_2);Reset(Dropdown_Etage_2);ClearCollect(Types_de_doc,'Helora - Types de documents')
- ScreenContainer7_2 <GroupContainer@1.5.0> 
  - Container13_2 <GroupContainer@1.5.0> 
    - Icon9_2 <Classic/Icon@2.5.0> OnSelect==Set(ViewPdf,false);Set(My_Site,"");Set(My_Bloc,"");Set(My_Pole,"");Navigate('Scr_Entretien choix',ScreenTransition.UnCoverRight)
    - Ic_Annuler_2 <Classic/Icon@2.5.0> OnSelect==Set(My_Level,"");
Set(My_Bloc,"");
Set(My_Site,"");
Set(My_Pole,"");

Reset(Dropdown_Pole_2);
Reset(Dropdown_Site_2);
Reset(Dropdown_Bloc_2);
Reset(Dropdown_Etage_2);
Set(ViewPdf,false);
Navigate(Scr_Entretien_Encodage,ScreenTransition.Cover)
    - Dropdown_Pole_2 <DropDown@0.0.45> Items==Distinct(colPôles,Description) | OnChange==
UpdateContext({ varPole: GetCodeDuPôle(Self.Selected.Value)});Reset(G_room)

//Set(My_Pole;LookUp('Liste des pôles';Description=Self.Selected.Value).Titre);;Set(My_Site;Blank());;ResetForm(F_Room)
    - Dropdown_Site_2 <DropDown@0.0.45> Items==//If(My_Pole="";[""];Distinct(Filter('Liste des sites';Pôle.Value=My_Pole);'nom complèt'))

    Distinct(Filter(colSites, Pôle.Value = varPole),'nom complèt') | OnChange==//Set(My_Site;LookUp('Liste des sites';'nom complèt'=Self.Selected.Value).Title);;ResetForm(F_Room)
UpdateContext({ varSite: GetCodeDuSite(Self.Selected.Value) });Reset(G_room)
    - Dropdown_Bloc_2 <DropDown@0.0.45> Items==//If(IsBlank(My_Site);[""];Distinct(Filter(Mes_Plateau;Site=My_Site);Bloc))
Distinct(Filter(colBU, Site = varSite),Bloc) | OnChange==//Set(My_Bloc;Self.Selected.Value)
UpdateContext({ varBloc: Self.Selected.Value });Reset(G_room)
    - Dropdown_Etage_2 <DropDown@0.0.45> Items==Distinct(Filter(colBU,Site=varSite && Bloc=varBloc),Etage) | OnChange==//Set(My_Level;Self.Selected.Value)
UpdateContext({ varEtage: Self.Selected.Value })
  - Cont_Table_2 <GroupContainer@1.5.0> 
    - Gallery3 <Gallery@2.15.0> Items=='Helora - Phases'
    - TextCanvas8 <Text@0.0.51> Text==Titre
  - BottomContainer1_2 <GroupContainer@1.5.0> 
    - Cont_Form_2 <GroupContainer@1.5.0> Visible==If(ViewPdf,false,true)
      - F_Room_2 <Form@2.4.4> DataSource=='HEL-ISE' | DefaultMode==If(var_Edit,FormMode.Edit,FormMode.View) | Item==G_extincteurs.Selected
        - Titre_DataCard2_2 <TypedDataCard@1.0.8> Default==ThisItem.Titre
          - DataCardKey42_2 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue42_2 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==DisplayMode.View | Value==Parent.Default
        - Nom local_DataCard2 <TypedDataCard@1.0.8> Default==ThisItem.'Nom local'
          - DataCardKey1 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue1 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==DisplayMode.View | Value==Parent.Default
        - Service_DataCard2 <TypedDataCard@1.0.8> Default==ThisItem.Service
          - DataCardKey2 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue2 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==DisplayMode.View | Value==Parent.Default
        - Surface_DataCard1_2 <TypedDataCard@1.0.8> Default==ThisItem.Surface | Update==Value(DataCardValue41_2.Value)
          - StarVisible36_2 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey41_2 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue41_2 <NumberInput@2.9.12> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage36_2 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - Type de local_DataCard1_2 <TypedDataCard@1.0.8> Default==ThisItem.'Type de local' | Update==DataCardValue48_2.Selected
          - StarVisible41_2 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey48_2 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue48_2 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'HEL-ISE'].'Type de local')
          - ErrorMessage41_2 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - Type de Sol_DataCard1_2 <TypedDataCard@1.0.8> Default==ThisItem.'Type de Sol' | Update==DataCardValue49_2.Selected
          - StarVisible42_2 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey49_2 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue49_2 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'HEL-ISE'].'Type de Sol')
          - ErrorMessage42_2 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
- Icon5_7 <Classic/Icon@2.5.0> OnSelect==SubmitForm(F_Room_2);Set(var_Edit,false) | Visible==If(ViewPdf=true,false,var_Edit)
- Ic_Edit_2 <Classic/Icon@2.5.0> OnSelect==Set(var_Edit,true) | Visible==If(ViewPdf=true,false,!var_Edit)
- Ic_Cancel_2 <Classic/Icon@2.5.0> OnSelect==Set(var_Edit,false) | Visible==If(ViewPdf=true,false,var_Edit)

## Scr_Entretien choix  (26 contrôles)
- ScreenContainer3_2 <GroupContainer@1.5.0> 
  - HeaderContainer4_4 <GroupContainer@1.5.0> 
    - Image7_3 <Image@2.2.3> Image=='HELORA_logo+baseline_neg' | OnSelect==Navigate(Scr_Select)
    - TextCanvas6_6 <Text@0.0.51> Text==
    - TextCanvas6_7 <Text@0.0.51> Text=="Nora"
    - Image6_3 <Image@2.2.3> Image==HELORA_logo_sigle_neg
    - Icon9_6 <Classic/Icon@2.5.0> OnSelect==Set(ViewPdf,false);Set(My_Site,"");Set(My_Bloc,"");Set(My_Pole,"");Navigate(Scr_Intendance,ScreenTransition.UnCoverRight)
  - MainContainer3_2 <GroupContainer@1.5.0> 
    - Container7_2 <GroupContainer@1.5.0> 
      - ImageContainer1_2 <GroupContainer@1.5.0> 
        - Image2_2 <Image@2.2.3> Image==faché | OnSelect==Navigate(Scr_Constat,ScreenTransition.CoverRight)
      - TitleContainer1_2 <GroupContainer@1.5.0> 
        - FeatureItemButton1_2 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate(Scr_Constat,ScreenTransition.CoverRight) | Text=="Constats"
        - DescriptionText1_2 <Text@0.0.51> Text=="Constats d'insalubrité due à l'incivisme ou aux travaux"
    - Container31_2 <GroupContainer@1.5.0> 
      - ImageContainer31_2 <GroupContainer@1.5.0> 
        - Image31_2 <Image@2.2.3> Image=='computer-and-people-svgrepo-com'
      - TitleContainer31_2 <GroupContainer@1.5.0> 
        - FeatureItemButton31_2 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | Text=="Reporting"
        - DescriptionText31_2 <Text@0.0.51> Text=="Survey | En construction"
    - Container41_2 <GroupContainer@1.5.0> 
      - ImageContainer41_2 <GroupContainer@1.5.0> 
        - Image41_2 <Image@2.2.3> Image=='listing-svgrepo-com' | OnSelect==Navigate(Scr_Entretien_Encodage,ScreenTransition.CoverRight)
      - TitleContainer41_2 <GroupContainer@1.5.0> 
        - FeatureItemButton41_2 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate(Scr_Entretien_Encodage,ScreenTransition.CoverRight) | Text=="Encodage"
        - DescriptionText41_2 <Text@0.0.51> Text=="Types de locaux - Types de sol"

## Scr_Entretien_constat  (80 contrôles)
  [screen] OnVisible: =Set(var_Edit,false);ClearCollect(Mes_Plateau,Helora_BU);Reset(Dropdown_Pole_1);Reset(Dropdown_Site_1);Reset(Dropdown_Bloc_1);Reset(Dropdown_Etage_1);
- ScreenContainer7_1 <GroupContainer@1.5.0> 
  - Container13_1 <GroupContainer@1.5.0> 
    - Icon9_1 <Classic/Icon@2.5.0> OnSelect==Set(ViewPdf,false);Set(My_Site,"");Set(My_Bloc,"");Set(My_Pole,"");Navigate(Scr_Select,ScreenTransition.UnCoverRight)
    - Ic_Annuler_1 <Classic/Icon@2.5.0> OnSelect==Set(My_Level,"");
Set(My_Bloc,"");
Set(My_Site,"");
Set(My_Pole,"");

Reset(Dropdown_Pole_1);
Reset(Dropdown_Site_1);
Reset(Dropdown_Bloc_1);
Reset(Dropdown_Etage_1);
Set(ViewPdf,false);
Navigate(Scr_Entretien_constat,ScreenTransition.Cover)
    - Dropdown_Pole_1 <DropDown@0.0.45> Items==Distinct('Liste des pôles',Description) | OnChange==Set(My_Pole,LookUp('Liste des pôles',Description=Self.Selected.Value).Titre);Set(My_Site,Blank());ResetForm(F_Room_1)
    - Dropdown_Site_1 <DropDown@0.0.45> Items==//If(My_Pole="";[""];Distinct(Filter('Liste des sites';Pôle.Value=My_Pole);'nom complèt'))
Active_Liste_Site | OnChange==Set(My_Site,LookUp('Liste des sites','nom complèt'=Self.Selected.Value).Title);ResetForm(F_Room_1)
    - Dropdown_Bloc_1 <DropDown@0.0.45> Items==If(IsBlank(My_Site),[""],Distinct(Filter(Mes_Plateau,Site=My_Site),Bloc)) | OnChange==Set(My_Bloc,Self.Selected.Value)
    - Dropdown_Etage_1 <DropDown@0.0.45> Items==Distinct(Filter(Mes_Plateau,Site=My_Site && Bloc=My_Bloc),Etage) | OnChange==Set(My_Level,Self.Selected.Value)
  - Cont_Table_1 <GroupContainer@1.5.0> 
    - G_room_1 <Gallery@2.15.0> Items=='Remarques Entretien'
      - Image11 <Image@2.2.3> Image==ThisItem.Preuve_Photo | OnSelect==Select(Parent)
      - Title10 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'Type de remarques'
      - Subtitle7 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Remarque
      - NextArrow7 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==Select(Parent) | Tooltip=="Afficher les détails de l'élément"
      - Separator8 <Rectangle@2.3.0> OnSelect==Select(Parent)
      - Rectangle10 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
      - Subtitle7_1 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Remarque
      - TextCanvas7 <Text@0.0.51> Text==ThisItem.Titre
      - TextCanvas7_1 <Text@0.0.51> Text==ThisItem.Date
    - TextCanvas5 <Text@0.0.51> Text=="Remarques"
  - BottomContainer1_1 <GroupContainer@1.5.0> 
    - Cont_Form_1 <GroupContainer@1.5.0> Visible==If(ViewPdf,false,true)
      - F_Room_1 <Form@2.4.4> DataSource=='HEL-ISE' | DefaultMode==If(var_Edit,FormMode.Edit,FormMode.View)
        - Titre_DataCard2_1 <TypedDataCard@1.0.8> Default==ThisItem.Titre
          - DataCardKey42_1 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue42_1 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==DisplayMode.View | Value==Parent.Default
        - Nom local_DataCard1_1 <TypedDataCard@1.0.8> Default==ThisItem.'Nom local' | Update==DataCardValue39_1.Value
          - StarVisible21_1 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey39_1 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue39_1 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage21_1 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - Service_DataCard1_1 <TypedDataCard@1.0.8> Default==ThisItem.Service | Update==DataCardValue40_1.Value
          - StarVisible22_1 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey40_1 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue40_1 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage22_1 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - DataCard1_1 <TypedDataCard@1.0.8> 
        - Surface_DataCard1_1 <TypedDataCard@1.0.8> Default==ThisItem.Surface | Update==Value(DataCardValue41_1.Value)
          - StarVisible36_1 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey41_1 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue41_1 <NumberInput@2.9.12> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage36_1 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - Périmètre_DataCard1_1 <TypedDataCard@1.0.8> Default==ThisItem.Périmètre | Update==Value(DataCardValue50_1.Value)
          - StarVisible43_1 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey50_1 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue50_1 <NumberInput@2.9.12> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage43_1 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - Hauteur Sous plafond_DataCard1_1 <TypedDataCard@1.0.8> Default==ThisItem.'Hauteur Sous plafond' | Update==Value(DataCardValue46_1.Value)
          - StarVisible39_1 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey46_1 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue46_1 <NumberInput@2.9.12> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage39_1 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - Degré de protection incendie_DataCard1_1 <TypedDataCard@1.0.8> Default==ThisItem.'Degré de protection incendie' | Update==DataCardValue44_1.Selected
          - StarVisible37_1 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey44_1 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue44_1 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'HEL-ISE'].'Degré de protection incendie')
          - ErrorMessage37_1 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - Degré de protection électrique_DataCard1_1 <TypedDataCard@1.0.8> Default==ThisItem.'Degré de protection électrique' | Update==DataCardValue45_1.Selected
          - StarVisible38_1 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey45_1 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue45_1 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'HEL-ISE'].'Degré de protection électrique')
          - ErrorMessage38_1 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - Amiante_DataCard1_1 <TypedDataCard@1.0.8> Default==ThisItem.Amiante | Update==DataCardValue51_1.Selected
          - StarVisible44_1 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey51_1 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue51_1 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'HEL-ISE'].Amiante)
          - ErrorMessage44_1 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - Type de local_DataCard1_1 <TypedDataCard@1.0.8> Default==ThisItem.'Type de local' | Update==DataCardValue48_1.Selected
          - StarVisible41_1 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey48_1 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue48_1 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'HEL-ISE'].'Type de local')
          - ErrorMessage41_1 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - Type de Sol_DataCard1_1 <TypedDataCard@1.0.8> Default==ThisItem.'Type de Sol' | Update==DataCardValue49_1.Selected
          - StarVisible42_1 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
          - DataCardKey49_1 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue49_1 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'HEL-ISE'].'Type de Sol')
          - ErrorMessage42_1 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
- Icon5_6 <Classic/Icon@2.5.0> OnSelect==SubmitForm(F_Room_1);Set(var_Edit,false) | Visible==If(ViewPdf=true,false,var_Edit)
- Ic_Edit_1 <Classic/Icon@2.5.0> OnSelect==Set(var_Edit,true) | Visible==If(ViewPdf=true,false,!var_Edit)
- Ic_Cancel_1 <Classic/Icon@2.5.0> OnSelect==Set(var_Edit,false) | Visible==If(ViewPdf=true,false,var_Edit)

## Scr_Home  (68 contrôles)
- Container3 <GroupContainer@1.5.0> 
  - G_POLE <Gallery@2.15.0> Items==Distinct('Liste des sites',Catégorie.Value)
    - Title3 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Value
    - NextArrow3 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==Select(Parent) | Tooltip=="Afficher les détails de l'élément"
    - Separator3 <Rectangle@2.3.0> OnSelect==Select(Parent)
    - Rectangle3 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
  - Gallery6 <Gallery@2.15.0> Items==Filter('Liste des sites','nom complèt'=G_Site.Selected.'nom complèt')
    - Title9 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'nom complèt'
    - Separator9 <Rectangle@2.3.0> OnSelect==Select(Parent)
    - Rectangle9 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
    - Container1 <GroupContainer@1.5.0> 
      - G_Res_Site <Gallery@2.15.0> Items==ThisItem.'Responsable de Site'
        - Title10_5 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.JobTitle
        - Subtitle7_5 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.DisplayName
        - Image6_5 <Image@2.2.3> Image==ThisItem.Picture | OnSelect==Select(Parent)
        - IconMail <Classic/Icon@2.5.0> OnSelect==//Launch("mailto:<anand.reckem@helora.be>")
Launch("mailto:"&Parent.Selected.Email&"?subject=NoraH - "&G_Site.Selected.'nom complèt'&" TMT")
      - G_Res_SIPP <Gallery@2.15.0> Items==ThisItem.'Responsable Prévention'
        - TN <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.JobTitle
        - TM <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.DisplayName
        - Separator10_1 <Rectangle@2.3.0> OnSelect==Select(Parent)
        - Rectangle10_1 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
        - Icon5_1 <Classic/Icon@2.5.0> OnSelect==//Launch("mailto:<anand.reckem@helora.be>")
Launch("mailto:"&Parent.Selected.Email&"?subject=NoraH - "&G_Site.Selected.'nom complèt'&" - SIPP")
        - Image6_6 <Image@2.2.3> Image==ThisItem.Picture | OnSelect==Select(Parent)
        - Title10_7 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Responsable prévention"
      - G_Res_maintenance <Gallery@2.15.0> Items==ThisItem.'Responsable Sécurité'
        - Title10_2 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.JobTitle
        - Subtitle7_2 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.DisplayName
        - Separator10_2 <Rectangle@2.3.0> OnSelect==Select(Parent)
        - Rectangle10_2 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
        - Icon5_3 <Classic/Icon@2.5.0> OnSelect==//Launch("mailto:<anand.reckem@helora.be>")
Launch("mailto:"&Parent.Selected.Email&"?subject=NoraH - "&G_Site.Selected.'nom complèt'&" - Sécurité")
        - Image6_8 <Image@2.2.3> Image==ThisItem.Picture | OnSelect==Select(Parent)
        - Title10_9 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Responsable sécurité"
      - G_Res_Sign <Gallery@2.15.0> Items==ThisItem.'Référent Signalisation'
        - Title10_3 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.JobTitle
        - Subtitle7_3 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.DisplayName
        - Separator10_3 <Rectangle@2.3.0> OnSelect==Select(Parent)
        - Rectangle10_3 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
        - Icon5_2 <Classic/Icon@2.5.0> OnSelect==//Launch("mailto:<anand.reckem@helora.be>")
Launch("mailto:"&Parent.Selected.Email&"?subject=NoraH - "&G_Site.Selected.'nom complèt'&" - Signalisation")
        - Image6_7 <Image@2.2.3> Image==ThisItem.Picture | OnSelect==Select(Parent)
        - Title10_8 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Référent signalisation"
      - G_dispatching <Gallery@2.15.0> Items==ThisItem.'Dispatching Maintenance'
        - Title10_4 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Dispatching maintenance:"
        - Subtitle7_4 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Value
        - Separator10_4 <Rectangle@2.3.0> OnSelect==Select(Parent)
        - Rectangle10_4 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
        - Icon5_4 <Classic/Icon@2.5.0> OnSelect==//Launch("mailto:<anand.reckem@helora.be>")
Launch("mailto:Service.maintenance@Helora.be?subject=NoraH - "&G_Site.Selected.'nom complèt'&" - Maintenance")
        - Title10_10 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Demande d'intervention"
      - G_Res_BIM <Gallery@2.15.0> Items==ThisItem.'Responsable BIM'
        - Title10_6 <Label@2.5.1> OnSelect==Select(Parent) | Text=="BIM Support"
        - Subtitle7_6 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.DisplayName
        - Separator10_5 <Rectangle@2.3.0> OnSelect==Select(Parent)
        - Rectangle10_5 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
        - Icon5_5 <Classic/Icon@2.5.0> OnSelect==//Launch("mailto:<anand.reckem@helora.be>")
Launch("mailto:Service.maintenance@Helora.be?subject=NoraH - "&G_Site.Selected.'nom complèt'&" - BIM")
        - Image6_9 <Image@2.2.3> Image==ThisItem.Picture | OnSelect==Select(Parent)
        - Title10_11 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Demande de renseignement "
    - NextArrow3_2 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==
Navigate(Scr_modification,ScreenTransition.CoverRight,{MonSite:G_Site.Selected.Title}) | Tooltip=="Afficher les détails de l'élément"
  - G_Site <Gallery@2.15.0> Items==Filter( 'Liste des sites',Catégorie.Value=Title3.Text)
    - Title3_1 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'nom complèt'
    - Separator3_1 <Rectangle@2.3.0> OnSelect==Select(Parent)
    - Rectangle3_1 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
- Cont_Titre <GroupContainer@1.5.0> 
  - Label2_2 <Label@2.5.1> Text=="NoraH"
  - Image1_4 <Image@2.2.3> Image==Helora
  - Label1_4 <Label@2.5.1> Text=="Helo-ise"
- Label6_2 <Label@2.5.1> Text=="Bonjour " & 'Utilisateursd’Office365'.MyProfile().GivenName&", "
- Label6_3 <Label@2.5.1> Text==DateValue(Now())
- Label6_4 <Label@2.5.1> Text=='Utilisateursd’Office365'.MyProfile().OfficeLocation
- Label6_7 <Label@2.5.1> Text=='Utilisateursd’Office365'.MyProfile().Department

## Scr_ISE  (135 contrôles)
  [screen] OnVisible: =Reset(Dropdown_Pole);Reset(Dropdown_Site);Reset(Dropdown_Bloc);Reset(Dropdown_Etage);UpdateContext({ varPole: Blank()});UpdateContext({varSite:Blank()});UpdateContext({varBloc:Blank()});UpdateContext({varEtage:Blank()});
- ScreenContainer7 <GroupContainer@1.5.0> 
  - Container13 <GroupContainer@1.5.0> 
    - Dropdown_Pole <DropDown@0.0.45> Items==Distinct(colPôles,Description) | OnChange==
UpdateContext({ varPole: GetCodeDuPôle(Self.Selected.Value)});Reset(G_room)

//Set(My_Pole;LookUp('Liste des pôles';Description=Self.Selected.Value).Titre);;Set(My_Site;Blank());;ResetForm(F_Room)
    - Dropdown_Site <DropDown@0.0.45> Items==//If(My_Pole="";[""];Distinct(Filter('Liste des sites';Pôle.Value=My_Pole);'nom complèt'))

    Distinct(Filter(colSites, Pôle.Value = varPole),'nom complèt') | OnChange==//Set(My_Site;LookUp('Liste des sites';'nom complèt'=Self.Selected.Value).Title);;ResetForm(F_Room)
UpdateContext({ varSite: GetCodeDuSite(Self.Selected.Value) });Reset(G_room)
    - Dropdown_Bloc <DropDown@0.0.45> Items==//If(IsBlank(My_Site);[""];Distinct(Filter(Mes_Plateau;Site=My_Site);Bloc))
Distinct(Filter(colBU, Site = varSite),Bloc) | OnChange==//Set(My_Bloc;Self.Selected.Value)
UpdateContext({ varBloc: Self.Selected.Value });Reset(G_room)
    - Dropdown_Etage <DropDown@0.0.45> Items==Distinct(Filter(colBU,Site=varSite && Bloc=varBloc),Etage) | OnChange==//Set(My_Level;Self.Selected.Value)
UpdateContext({ varEtage: Self.Selected.Value })
    - Ic_Annuler <Classic/Icon@2.5.0> OnSelect==Set(My_Level,"");
Set(My_Bloc,"");
Set(My_Site,"");
Set(My_Pole,"");

Reset(Dropdown_Pole);
Reset(Dropdown_Site);
Reset(Dropdown_Bloc);
Reset(Dropdown_Etage);
Set(ViewPdf,false);
Navigate(Scr_ISE,ScreenTransition.Cover)
    - Icon9 <Classic/Icon@2.5.0> OnSelect==Set(ViewPdf,false);Set(My_Site,"");Set(My_Bloc,"");Set(My_Pole,"");Navigate(Scr_Select,ScreenTransition.UnCoverRight)
    - Icon2 <Classic/Icon@2.5.0> OnSelect==
Navigate(Scr_Doc_Mngt, ScreenTransition.CoverRight,{ varPole: GetCodeDuPôle(Dropdown_Pole.Selected.Value), varSite: GetCodeDuSite(Dropdown_Site.Selected.Value),varEtage: Dropdown_Etage.Selected.Value, varBloc: Dropdown_Bloc.Selected.Value, varMode : false, m
  - Cont_Table <GroupContainer@1.5.0> 
    - G_room <Gallery@2.15.0> Items==Filter('HEL-ISE',BU=varSite&"/"&varBloc&"/"&varEtage)
      - T_Titre_2 <Text@0.0.51> Text==ThisItem.Titre
      - T_Pole_1 <Text@0.0.51> Text==
    ThisItem.Pôle
      - T_site_1 <Text@0.0.51> Text==
    ThisItem.Site
      - T_bloc_1 <Text@0.0.51> Text==
    ThisItem.Bloc
      - T_Etage_1 <Text@0.0.51> Text==
    ThisItem.Etage
      - T_numéro_1 <Text@0.0.51> Text==
    ThisItem.Numéro
      - T_Nom_du_local_1 <Text@0.0.51> Text==
    ThisItem.'Nom local'
      - T_Nom_Service_1 <Text@0.0.51> Text==
    ThisItem.Service
      - Helora_BU_1 <Text@0.0.51> Text==
    ThisItem.BU
      - T_Depart_1 <Text@0.0.51> Text==ThisItem.'Nom du Département'
      - T_peri_1 <Text@0.0.51> Text==
    Text(ThisItem.Périmètre)
      - T_Hspf_1 <Text@0.0.51> Text==
    Text(ThisItem.'Hauteur Sous plafond')
      - T_surface_1 <Text@0.0.51> Text==
    Text(ThisItem.Surface)
      - T_RF_1 <Text@0.0.51> Text==
    ThisItem.'Degré de protection incendie'.Value
      - T_PROT_EL_1 <Text@0.0.51> Text==
    ThisItem.'Degré de protection électrique'.Value
      - T_Type_sol_1 <Text@0.0.51> Text==
    ThisItem.'Type de Sol'.Value
      - T_Type_Local_1 <Text@0.0.51> Text==
    ThisItem.'Type de local'.Value
      - T_Amiante_1 <Text@0.0.51> Text==
    ThisItem.Amiante.Value
    - Container6_1 <GroupContainer@1.5.0> 
      - TT1_20 <Text@0.0.51> Text=="Titre"
      - TT1_21 <Text@0.0.51> Text=="Pôle"
      - TT1_22 <Text@0.0.51> Text=="Site"
      - TT1_23 <Text@0.0.51> Text=="Bloc"
      - TT1_24 <Text@0.0.51> Text=="LvL"
      - TT1_25 <Text@0.0.51> Text=="#"
      - TT1_26 <Text@0.0.51> Text=="Nom du local"
      - TT1_27 <Text@0.0.51> Text=="Service"
      - TT1_28 <Text@0.0.51> Text=="Dpt"
      - TT1_29 <Text@0.0.51> Text=="BU"
      - TT1_30 <Text@0.0.51> Text=="S(m²)"
      - TT1_31 <Text@0.0.51> Text=="P(m)"
      - TT1_32 <Text@0.0.51> Text=="Hsfp"
      - TT1_33 <Text@0.0.51> Text=="EI"
      - TT1_34 <Text@0.0.51> Text=="EL"
      - TT1_35 <Text@0.0.51> Text=="Type de sol"
      - TT1_37 <Text@0.0.51> Text=="Type de local"
      - TT1_38 <Text@0.0.51> Text=="Amiante"
  - BottomContainer1 <GroupContainer@1.5.0> 
    - Con_MyPdf <GroupContainer@1.5.0> 
      - Gallery2 <Gallery@2.15.0> Items==
Filter('HEL-Element',StartsWith('Numéro du local GMAO',G_room.Selected.Titre)) | Visible==ViewPdf
        - Image3 <Image@2.2.3> Image==ThisItem.Photo | OnSelect==Select(Parent)
        - Title4 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'Type Element'
        - Subtitle1 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.GMAO
        - NextArrow2 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==Launch(ThisItem.'Lien vers l’élément')
//Select(Parent) | Tooltip=="Afficher les détails de l'élément"
        - Separator4 <Rectangle@2.3.0> OnSelect==Select(Parent)
        - Rectangle4 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
        - Subtitle1_3 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Garantie du " & First(Split(Text(ThisItem.'Garantie: Date de début'.Value), "T")).Value &" au " &First(Split(Text(ThisItem.'Garantie: Date de fin'.Value), "T")).Value
        - Subtitle1_5 <Label@2.5.1> OnSelect==Select(Parent) | Text==Text(ThisItem.'Garantie: Firme'.Value)
        - Subtitle1_6 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'Garantie: Référence'.Value
        - Subtitle1_4 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Entretien du " & First(Split(Text(ThisItem.'C_Entretien:Début'.Value), "T")).Value &" au " &First(Split(Text(ThisItem.'C_Entretien:Fin'.Value), "T")).Value
        - Subtitle1_7 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'C_Entretien:Firme'.Value
        - Subtitle1_8 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Contrat n°: "&ThisItem.'C_Entretien:numero contrat'.Value
        - Subtitle1_9 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Projet.Value & " | "& ThisItem.'Projet: Description'.Value
        - Subtitle1_10 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Réceptionné le "&First(Split(Text(ThisItem.'Projet: Fin'.Value), "T")).Value
        - Subtitle1_11 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Project"
        - Subtitle1_12 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Garantie:"
        - Subtitle1_13 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Entretien:"
      - Gallery4 <Gallery@2.15.0> Items==Distinct('HEL-Element',Discipline) | Visible==!ViewPdf
        - Image8 <Image@2.2.3> Image==First(Filter('HEL-Element',Discipline=Title6.Text)).Photo | OnSelect==Select(Parent)
        - Title6 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Value
        - Subtitle4 <Label@2.5.1> OnSelect==Select(Parent) | Text==CountRows(Filter('HEL-Element','Numéro du local GMAO'=G_room.Selected.Titre && Discipline=Title6.Text)) & " élements"
        - NextArrow4 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==Select(Parent) | Tooltip=="Afficher les détails de l'élément"
        - Separator5 <Rectangle@2.3.0> OnSelect==Select(Parent)
        - Rectangle6 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
    - Cont_Form <GroupContainer@1.5.0> Visible==If(ViewPdf,false,true)
      - F_Room <Form@2.4.4> DataSource=='HEL-ISE' | DefaultMode==If(var_Edit,FormMode.Edit,FormMode.View) | Item==G_room.Selected
        - Titre_DataCard2 <TypedDataCard@1.0.8> Default==ThisItem.Titre
          - DataCardKey42 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue42 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==DisplayMode.View | Value==Parent.Default
        - Nom local_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Nom local' | Update==DataCardValue39.Value
          - DataCardKey39 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue39 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage21 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible21 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Service_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Service | Update==DataCardValue40.Value
          - DataCardKey40 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue40 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage22 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible22 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - DataCard1 <TypedDataCard@1.0.8> 
        - Surface_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Surface | Update==Value(DataCardValue41.Value)
          - DataCardKey41 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue41 <NumberInput@2.9.12> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage36 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible36 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Périmètre_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Périmètre | Update==Value(DataCardValue50.Value)
          - DataCardKey50 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue50 <NumberInput@2.9.12> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage43 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible43 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Hauteur Sous plafond_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Hauteur Sous plafond' | Update==Value(DataCardValue46.Value)
          - DataCardKey46 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue46 <NumberInput@2.9.12> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage39 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible39 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Degré de protection incendie_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Degré de protection incendie' | Update==DataCardValue44.Selected
          - DataCardKey44 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue44 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'HEL-ISE'].'Degré de protection incendie')
          - ErrorMessage37 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible37 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Degré de protection électrique_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Degré de protection électrique' | Update==DataCardValue45.Selected
          - DataCardKey45 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue45 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'HEL-ISE'].'Degré de protection électrique')
          - ErrorMessage38 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible38 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Amiante_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Amiante | Update==DataCardValue51.Selected
          - DataCardKey51 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue51 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'HEL-ISE'].Amiante)
          - ErrorMessage44 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible44 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Type de local_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Type de local' | Update==DataCardValue48.Selected
          - DataCardKey48 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue48 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'HEL-ISE'].'Type de local')
          - ErrorMessage41 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible41 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Type de Sol_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Type de Sol' | Update==DataCardValue49.Selected
          - DataCardKey49 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue49 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'HEL-ISE'].'Type de Sol')
          - ErrorMessage42 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible42 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
- Ic_Edit <Classic/Icon@2.5.0> OnSelect==Set(var_Edit,true) | Visible==If(ViewPdf=true,false,!var_Edit)
- Ic_Cancel <Classic/Icon@2.5.0> OnSelect==Set(var_Edit,false) | Visible==If(ViewPdf=true,false,var_Edit)
- Icon5 <Classic/Icon@2.5.0> OnSelect==SubmitForm(F_Room);Set(var_Edit,false) | Visible==If(ViewPdf=true,false,var_Edit)
- Ic_Expand <Classic/Icon@2.5.0> OnSelect==If(ViewPdf=true,Set(ViewPdf,false),Set(ViewPdf,true));Set(var_Edit,!var_Edit)

## Scr_Import  (52 contrôles)
  [screen] Fill: =App.Theme.Colors.PrimaryForeground
- HeaderContainer4_2 <GroupContainer@1.5.0> 
  - Image7_1 <Image@2.2.3> Image=='HELORA_logo+baseline_neg'
  - TextCanvas6_2 <Text@0.0.51> Text=="Importer"
  - TextCanvas6_3 <Text@0.0.51> Text=="Nora"
  - Image6_1 <Image@2.2.3> Image==HELORA_logo_sigle_neg
- G_import <Gallery@2.15.0> Items==T_Import_PwApps
  - T_Titre <Text@0.0.51> Text==ThisItem.Titre
  - T_Pole <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Pôle),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).Pôle,
    ThisItem.Pôle
)
  - T_site <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Site),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).Site,
    ThisItem.Site
)
  - T_bloc <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Bloc),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).Bloc,
    ThisItem.Bloc
)
  - T_Etage <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Etage),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).Etage,
    ThisItem.Etage
)
  - T_numéro <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Numéro),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).Numéro,
    ThisItem.Numéro
)
  - T_Existe <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Existe?'),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).'Existe?',
    ThisItem.'Existe?'
)
  - T_Nom_du_local <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Nom local'),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).'Nom local',
    ThisItem.'Nom local'
)
  - T_Nom_Service <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Service),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).Service,
    ThisItem.Service
)
  - T_Bu <Text@0.0.51> Text==If(
    IsBlank(ThisItem.BU),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).BU,
    ThisItem.BU
)
  - T_Depart <Text@0.0.51> Text==ThisItem.'Nom du Département'
  - T_peri <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Périmètre),
    Text(First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).Périmètre),
    Text(ThisItem.Périmètre)
)
  - T_Hspf <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Hauteur Sous plafond'),
    Text(
        First(
            Filter(
                'HEL-ISE',
                StartsWith(
                    Titre,
                    T_Titre.Text
                )
            )
        ).'Hauteu
  - T_surface <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Surface),
    Text(First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).Surface),
    Text(ThisItem.Surface)
)
  - T_RF <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Degré de protection incendie'),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).'Degré de protection incendie'.Value,
    ThisItem.'Degré de protection incendie'
)
  - T_PROT_EL <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Degré de protection électrique'),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).'Degré de protection électrique'.Value,
    ThisItem.'Degré de protection électrique'
)
  - T_Type_sol <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Type de Sol'),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).'Type de Sol'.Value,
    ThisItem.'Type de Sol'
)
  - T_Type_Local <Text@0.0.51> Text==If(
    IsBlank(ThisItem.'Type de local'),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).'Type de local'.Value,
    ThisItem.'Type de local'
)
  - T_Amiante <Text@0.0.51> Text==If(
    IsBlank(ThisItem.Amiante),
    First(Filter('HEL-ISE', StartsWith(Titre, T_Titre.Text))).Amiante.Value,
    ThisItem.Amiante
)
- ButtonCanvas4 <Button@0.0.45> OnSelect==//ForAll(T_Import_PwApps;

 // Patch('HEL-ISE';First(Filter('HEL-ISE';StartsWith(Titre ;ThisRecord.Nom)));{'Degré de protection incendie':{Value : "60"}}))

//Patch(Filter('HEL-ISE';Titre="CHJ/A/N00/001");{'Degré de protection incendie': {value : "60"}
 | Text=="Update"
- ButtonCanvas6 <Button@0.0.45> OnSelect==Refresh(T_Import_PwApps) | Text=="Refresh"
- Container6 <GroupContainer@1.5.0> 
  - TT1 <Text@0.0.51> Text=="Titre"
  - TT1_1 <Text@0.0.51> Text=="Pôle"
  - TT1_2 <Text@0.0.51> Text=="Site"
  - TT1_3 <Text@0.0.51> Text=="Bloc"
  - TT1_4 <Text@0.0.51> Text=="LvL"
  - TT1_5 <Text@0.0.51> Text=="#"
  - TT1_6 <Text@0.0.51> Text=="Nom du local"
  - TT1_7 <Text@0.0.51> Text=="Service"
  - TT1_8 <Text@0.0.51> Text=="Dpt"
  - TT1_9 <Text@0.0.51> Text=="BU"
  - TT1_10 <Text@0.0.51> Text=="S(m²)"
  - TT1_11 <Text@0.0.51> Text=="P(m)"
  - TT1_12 <Text@0.0.51> Text=="Hsfp"
  - TT1_13 <Text@0.0.51> Text=="EI"
  - TT1_14 <Text@0.0.51> Text=="EL"
  - TT1_15 <Text@0.0.51> Text=="Type de sol"
  - TT1_16 <Text@0.0.51> Text=="Type de sol"
  - TT1_17 <Text@0.0.51> Text=="Type de local"
  - TT1_18 <Text@0.0.51> Text=="Amiante"
  - TT1_19 <Text@0.0.51> Text=="Actif"
- ButtonCanvas6_1 <Button@0.0.45> OnSelect==Launch("https://helorabe.sharepoint.com/:x:/r/sites/masterplan/_layouts/15/Doc.aspx?sourcedoc=%7BD399EACB-277C-49D6-A75B-0116EA2F2BDB%7D&file=Helo-Ise.xlsx") | Text=="Ouvrir Excel"
- DropdownCanvas1 <DropDown@0.0.45> Items==Distinct('Liste des projets',Nom)
- T_Titre_1 <Text@0.0.51> Text=="Numéro Projet :"
- Icon8 <Classic/Icon@2.5.0> OnSelect==Navigate(Scr_Select_Building_info_modeling,ScreenTransition.UnCoverRight)

## Scr_Intendance  (38 contrôles)
- ScreenContainer3_1 <GroupContainer@1.5.0> 
  - HeaderContainer4_3 <GroupContainer@1.5.0> 
    - Image7_2 <Image@2.2.3> Image=='HELORA_logo+baseline_neg' | OnSelect==Navigate(Scr_Select)
    - TextCanvas6_4 <Text@0.0.51> Text==
    - TextCanvas6_5 <Text@0.0.51> Text=="Nora"
    - Image6_2 <Image@2.2.3> Image==HELORA_logo_sigle_neg
    - Icon9_5 <Classic/Icon@2.5.0> OnSelect==Set(ViewPdf,false);Set(My_Site,"");Set(My_Bloc,"");Set(My_Pole,"");Navigate(Scr_Select,ScreenTransition.UnCoverRight)
  - MainContainer3_1 <GroupContainer@1.5.0> 
    - Container7_1 <GroupContainer@1.5.0> 
      - ImageContainer1_1 <GroupContainer@1.5.0> 
        - Image2_1 <Image@2.2.3> Image==mop | OnSelect==Navigate('Scr_Entretien choix',ScreenTransition.CoverRight)
      - TitleContainer1_1 <GroupContainer@1.5.0> 
        - FeatureItemButton1_1 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate('Scr_Entretien choix',ScreenTransition.CoverRight) | Text=="Entretien et propreté"
        - DescriptionText1_1 <Text@0.0.51> Text=="Type de locaux - Surfaces - Constats"
    - Container22_1 <GroupContainer@1.5.0> 
      - ImageContainer21_1 <GroupContainer@1.5.0> 
        - Image51_2 <Image@2.2.3> Image==biotech | OnSelect==Navigate(Scr_BioTech_Choix,ScreenTransition.CoverRight)
      - TitleContainer21_1 <GroupContainer@1.5.0> 
        - FeatureItemButton21_1 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate(Scr_ISE,ScreenTransition.Cover) | Text=="Bio-Technique"
        - DescriptionText21_1 <Text@0.0.51> Text=="Techniques spécifiques Hospi"
    - Container31_1 <GroupContainer@1.5.0> 
      - ImageContainer31_1 <GroupContainer@1.5.0> 
        - Image31_1 <Image@2.2.3> Image=='fire-prevention'
      - TitleContainer31_1 <GroupContainer@1.5.0> 
        - FeatureItemButton31_1 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate(Scr_SIPP_Main,ScreenTransition.CoverRight) | Text=="Prévention et sécurité"
        - DescriptionText31_1 <Text@0.0.51> Text=="Plan de sécurité - Listing extincteurs - Listing Hydrants Centraux Incendie"
    - Container41_1 <GroupContainer@1.5.0> 
      - ImageContainer41_1 <GroupContainer@1.5.0> 
        - Image41_1 <Image@2.2.3> Image==mechanic
      - TitleContainer41_1 <GroupContainer@1.5.0> 
        - FeatureItemButton41_1 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | Text=="Maintenance"
        - DescriptionText41_1 <Text@0.0.51> Text=="GMAO - Documentation - Gestion"
    - Container51_1 <GroupContainer@1.5.0> 
      - ImageContainer51_1 <GroupContainer@1.5.0> 
        - Image51_1 <Image@2.2.3> Image=='save-the-world'
      - TitleContainer51_1 <GroupContainer@1.5.0> 
        - FeatureItemButton51_1 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect== | Text=="Environnement"
        - DescriptionText51_1 <Text@0.0.51> Text=="Consommation - Relevés compteurs"

## Scr_Loading  (28 contrôles)
  [screen] OnVisible: =UpdateContext({ToPdf : PDF(Cont_Pdf,{ExpandContainers : true}) });
UpdateContext({ID_excel:Text(CountRows(AddColumns('Heloise - Room Change Request',Vrai,true))+1)});
UpdateContext({ID_excelEnForme : Switch(Len(ID_excel),1,"000"&ID_excel,2,"00"&ID_excel,3,"0"&ID_excel,ID_excel)});
Set(creationRe
- Cont_Titre_3 <GroupContainer@1.5.0> 
  - Label2_8 <Label@2.5.1> Text=="NoraH"
  - Image1_7 <Image@2.2.3> Image==Helora
- Container5 <GroupContainer@1.5.0> 
  - iconCircle1 <Circle@2.3.0> Visible==creationRequete
  - Icheck <Classic/Icon@2.5.0> OnSelect==Navigate(
    Scr_modification,
    ScreenTransition.CoverRight,
    {
        MySite: MySite
    }
) | Visible==creationRequete
  - L1 <Label@2.5.1> Text=="Cette opération s’est effectuée correctement" | Visible==creationRequete
  - LblSuccessMsg1_1 <Label@2.5.1> Text=="Création de la requête"
  - Spinner1 <Spinner@1.4.6> Visible==Not(creationRequete)
- Container5_2 <GroupContainer@1.5.0> 
  - iconCircle1_2 <Circle@2.3.0> Visible==changement
  - Icheck_2 <Classic/Icon@2.5.0> OnSelect==Navigate(
    Scr_modification,
    ScreenTransition.CoverRight,
    {
        MySite: MySite
    }
) | Visible==changement
  - L1_2 <Label@2.5.1> Text=="Cette opération s’est effectuée correctement" | Visible==changement
  - LblSuccessMsg1_3 <Label@2.5.1> Text=="Ecriture dans la base de données"
  - Spinner1_2 <Spinner@1.4.6> Visible==Not(changement)
- Container5_3 <GroupContainer@1.5.0> 
  - iconCircle1_3 <Circle@2.3.0> Visible==inventaire
  - Icheck_3 <Classic/Icon@2.5.0> OnSelect==Navigate(
    Scr_modification,
    ScreenTransition.CoverRight,
    {
        MySite: MySite
    }
) | Visible==inventaire
  - L1_3 <Label@2.5.1> Text=="Cette opération s’est effectuée correctement" | Visible==inventaire
  - LblSuccessMsg1_4 <Label@2.5.1> Text=="Création du backup"
  - Spinner1_3 <Spinner@1.4.6> Visible==Not(inventaire)
- Container5_4 <GroupContainer@1.5.0> 
  - iconCircle1_4 <Circle@2.3.0> Visible==mailling
  - Icheck_4 <Classic/Icon@2.5.0> OnSelect==Navigate(
    Scr_modification,
    ScreenTransition.CoverRight,
    {
        MySite: MySite
    }
) | Visible==mailling
  - L1_4 <Label@2.5.1> Text=="Cette opération s’est effectuée correctement" | Visible==mailling
  - LblSuccessMsg1_5 <Label@2.5.1> Text=="Envoi du récipissé"
  - Spinner1_4 <Spinner@1.4.6> Visible==Not(creationRequete)
- IC_New <Classic/Icon@2.5.0> OnSelect==Navigate('SCR_chargement Data Base',ScreenTransition.CoverRight)

## Scr_Preview  (20 contrôles)
  [screen] Height: =794
  [screen] OnVisible: =//UpdateContext({ToPdf : PDF(Cont_Pdf;{ExpandContainers : true}) });;Send2sharepoint.Run({file:{name : nameOfFile & ".pdf"; contentBytes : ToPdf}});;
UpdateContext(
    {
        NumeroDeRequete: Text(CountRows(
            AddColumns(
                'Heloise - Room Change Request',
              
  [screen] Width: =1123
- Cont_Pdf <GroupContainer@1.5.0> 
  - Cont_Titre_2 <GroupContainer@1.5.0> 
    - Image1_6 <Image@2.2.3> Image==Helora
    - Label3_4 <Label@2.5.1> Text=="Inventory Site Exploitation change"
  - Container4_1 <GroupContainer@1.5.0> 
    - L_UserMail_1 <Label@2.5.1> Text=='Utilisateursd’Office365'.MyProfile().DisplayName & " | " & 'Utilisateursd’Office365'.MyProfile().Mail
    - L_Date_1 <Label@2.5.1> Text==date
//DateValue(Now())
    - Label3_3 <Label@2.5.1> Text==LookUp('Liste des projets',Nom=(Substitute(L_Date_2.Text,"N° Dossier: BIM-","")),NumFM)&" | "&DropD_Raison.SelectedText.Value
    - L_UserMail_2 <Label@2.5.1> Text=='Utilisateursd’Office365'.MyProfile().OfficeLocation
    - L_UserMail_3 <Label@2.5.1> Text=='Utilisateursd’Office365'.MyProfile().Department
    - L_Date_2 <Label@2.5.1> Text=="N° Dossier: "& T_NumRaison.Text
    - L_Date_3 <Label@2.5.1> Text=="Change ID: "& nameOfFile
  - Table3 <Table@1.0.278> Items==matable
    - Nr1 <TableDataField@1.5.0> 
    - Service_Obsolète1 <TableDataField@1.5.0> 
    - Nom_Obsolète1 <TableDataField@1.5.0> 
    - Nouveau_Nom1 <TableDataField@1.5.0> 
    - Nouveau_Service1 <TableDataField@1.5.0> 
- Ic_Save <Classic/Icon@2.5.0> OnSelect==UpdateContext({
    ToPdf: PDF(Cont_Pdf, {Size: "A4", Orientation: "Landscape", ExpandContainers: true})

    //ToPdf: PDF(Cont_Pdf; {ExpandContainers: true})
});
//Set(temp;{file:{name:"HELO-ISE-" & T_NumRaison.Text & "-" & numEnForme & ".pdf";contentBytes:T
- Ic_Back <Classic/Icon@2.5.0> OnSelect==Navigate(Scr_modification,ScreenTransition.UnCoverRight,{EditMode:true})

## Scr_Prisme  (47 contrôles)
- Grid1 <GroupContainer@1.5.0> 
  - HeaderContainer2 <GroupContainer@1.5.0> 
    - Icon9_14 <Classic/Icon@2.5.0> OnSelect==Set(ViewPdf,false);Set(My_Site,"");Set(My_Bloc,"");Set(My_Pole,"");Back();
    - Image7_9 <Image@2.2.3> Image=='HELORA_logo+baseline_neg' | OnSelect==Navigate(Scr_Select)
    - TextCanvas6_18 <ModernText@1.0.0> Text=="PRISME"
    - TextCanvas6_19 <Text@0.0.51> Text==""
  - SidebarContainer1 <GroupContainer@1.5.0> 
    - Form3 <Form@2.4.4> DataSource==PRISME | DefaultMode==FormMode.New
      - DataCard2 <TypedDataCard@1.0.8> 
        - DataCardKey58_1 <Text@0.0.51> Text=="Site"
        - ComboBoxPhase_1 <ModernCombobox@1.1.2> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==Blank() | DisplayMode==Parent.DisplayMode | Items== Distinct(Filter(colSites, Pôle.Value = "PO1"),'nom complèt') | OnChange==UpdateContext({ varSite: GetCodeDuSite(Self.Selected.Value) });
      - DataCard3 <TypedDataCard@1.0.8> 
        - DataCardKey58_2 <Text@0.0.51> Text=="Bloc"
        - ComboBoxPhase_2 <ModernCombobox@1.1.2> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==Blank() | DisplayMode==Parent.DisplayMode | Items==Distinct(Filter(colBU, Site = varSite),Bloc) | OnChange==UpdateContext({ varBloc: Self.Selected.Value });
      - DataCard4 <TypedDataCard@1.0.8> 
        - DataCardKey58_3 <Text@0.0.51> Text=="Etage"
        - ComboBoxPhase_3 <ModernCombobox@1.1.2> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==Blank() | DisplayMode==Parent.DisplayMode | Items==Distinct(Filter(colBU,Site=varSite && Bloc=varBloc),Etage) | OnChange==UpdateContext({ varEtage: Self.Selected.Value });
      - BU_DataCard3 <TypedDataCard@1.0.8> Default==ThisItem.BU | Update==ComboBoxBU.Selected
        - DataCardKey56 <ModernText@1.0.0> Text==Parent.DisplayName
        - ComboBoxBU <ModernCombobox@1.1.2> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==Filter(
    Choices([@PRISME].BU),
    Value = varSite & "/" & varBloc & "/" & varEtage
) | DisplayMode==Parent.DisplayMode | Items==Filter(
    Choices([@PRISME].BU),
    Value = varSite & "/" & varBloc & "/" & varEtage
)
//Choices([@PRISME].BU)
        - ErrorMessage52 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible52 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Type_de_Doc_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Type_de_Doc | Update==ComboBoxTypeDoc.Selected
        - DataCardKey54 <Text@0.0.51> Text==Parent.DisplayName
        - ComboBoxTypeDoc <ModernCombobox@1.1.2> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@PRISME].Type_de_Doc)
        - ErrorMessage50 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible50 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Disc_Type_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Disc_Type | Update==ComboBoxDisc.Selected
        - DataCardKey55 <Text@0.0.51> Text==Parent.DisplayName
        - ComboBoxDisc <ModernCombobox@1.1.2> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@PRISME].Disc_Type)
        - ErrorMessage51 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible51 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Phase_DataCard2 <TypedDataCard@1.0.8> Default==ThisItem.Phase | Update==ComboBoxPhase.Selected
        - DataCardKey58 <Text@0.0.51> Text==Parent.DisplayName
        - ComboBoxPhase <ModernCombobox@1.1.2> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@PRISME].Phase)
        - ErrorMessage54 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible54 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
  - MainContainer2 <GroupContainer@1.5.0> 
    - Gallery1 <Gallery@2.15.0> Items==Filter(
 PRISME,
 
 IsBlank(ComboBoxBU.Selected.Value) || BU.Value = ComboBoxBU.Selected.Value,
 IsBlank(ComboBoxTypeDoc.Selected.Value) || Type_de_Doc.Value = ComboBoxTypeDoc.Selected.Value,
 IsBlank(ComboBoxDisc.Selected.Value) || Disc_Type.Value = Com
      - Image5 <Image@2.2.3> Image==ThisItem.Miniature.Small | OnSelect==Select(Parent)
      - Title5 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Type_de_Doc.Value&" "&ThisItem.'Disc_Type: Discipline'.Value & " - " & ThisItem.'Disc_Type: Technique'.Value & " site " & ThisItem.'BU: Site'.Value & " bloc " & ThisItem.'BU: Bloc'.Value & " étage " &ThisItem.'BU: Etage'.Value
      - Subtitle2 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'Phase: BIM_Phase'.Value& "-" &
ThisItem.'BU: Pôle'.Value & "-"
& ThisItem.'BU: Site'.Value&"-"
&ThisItem.'BU: Bloc'.Value & "-"
&ThisItem.'BU: Etage'.Value & "-"
&ThisItem.'Type_de_Doc: Trigramme_Type_de_doc'.Value & "-"
&ThisItem.'Disc_Type: Trigra
      - NextArrow5 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==Launch(ThisItem.'Lien vers l’élément') | Tooltip=="Afficher les détails de l'élément"
      - Separator7 <Rectangle@2.3.0> OnSelect==Select(Parent)
      - Rectangle8 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
- ButtonCanvas8 <Button@0.0.45> OnSelect==ResetForm(Form3);UpdateContext({ varBloc: "",varEtage:"",varSite:"" }); | Text=="Reset"
- ButtonCanvas8_1 <Button@0.0.45> OnSelect==Launch("https://helorabe.sharepoint.com/:f:/s/masterplan/IgDntL5SLqLORozGnXKoNbfyAfuo9Cr3BwmR3KTIrm5l00k?nav=M2IyOGFmOGUtZjBlOS00ODhiLWE2Y2ItZDFmZmUxMzNkNzQ4") | Text=="Upload"

## Scr_SIPP_Extincteur  (107 contrôles)
  [screen] OnVisible: =Reset(Dropdown_Pole_5);Reset(Dropdown_Site_5);Reset(Dropdown_Bloc_5);Reset(Dropdown_Etage_6);UpdateContext({ varPole: Blank()});UpdateContext({varSite:Blank()});UpdateContext({varBloc:Blank()});UpdateContext({varEtage:Blank()});
- ScreenContainer7_5 <GroupContainer@1.5.0> 
  - Container13_4 <GroupContainer@1.5.0> 
    - Dropdown_Pole_5 <DropDown@0.0.45> Items==Distinct(colPôles,Description) | OnChange==
UpdateContext({ varPole: GetCodeDuPôle(Self.Selected.Value)});Reset(G_extincteurs)

//Set(My_Pole;LookUp('Liste des pôles';Description=Self.Selected.Value).Titre);;Set(My_Site;Blank());;ResetForm(F_Room)
    - Dropdown_Site_5 <DropDown@0.0.45> Items==//If(My_Pole="";[""];Distinct(Filter('Liste des sites';Pôle.Value=My_Pole);'nom complèt'))

    Distinct(Filter(colSites, Pôle.Value = varPole),'nom complèt') | OnChange==//Set(My_Site;LookUp('Liste des sites';'nom complèt'=Self.Selected.Value).Title);;ResetForm(F_Room)
UpdateContext({ varSite: GetCodeDuSite(Self.Selected.Value) });Reset(G_extincteurs)
    - Dropdown_Bloc_5 <DropDown@0.0.45> Items==//If(IsBlank(My_Site);[""];Distinct(Filter(Mes_Plateau;Site=My_Site);Bloc))
Distinct(Filter(colBU, Site = varSite),Bloc) | OnChange==//Set(My_Bloc;Self.Selected.Value)
UpdateContext({ varBloc: Self.Selected.Value });Reset(G_extincteurs)
    - Dropdown_Etage_6 <DropDown@0.0.45> Items==Distinct(Filter(colBU,Site=varSite && Bloc=varBloc),Etage) | OnChange==//Set(My_Level;Self.Selected.Value)
UpdateContext({ varEtage: Self.Selected.Value })
    - Ic_Annuler_4 <Classic/Icon@2.5.0> OnSelect==Set(My_Level,"");
Set(My_Bloc,"");
Set(My_Site,"");
Set(My_Pole,"");

Reset(Dropdown_Pole_5);
Reset(Dropdown_Site_5);
Reset(Dropdown_Bloc_5);
Reset(Dropdown_Etage_6);
Set(ViewPdf,false);
Navigate(Scr_SIPP_Extincteur,ScreenTransition.Cover)
    - Icon9_13 <Classic/Icon@2.5.0> OnSelect==Set(ViewPdf,false);Set(My_Site,"");Set(My_Bloc,"");Set(My_Pole,"");Navigate(Scr_SIPP_Main,ScreenTransition.UnCoverRight)
    - Ic_Mail <Classic/Icon@2.5.0> OnSelect==// Sujet identique à ta logique
Set(
    varSubject,
    "NoraH - Listing Extincteurs " & varPole & "-" & varSite & "-" & varBloc &
    If(!IsBlank(varEtage), " - " & varEtage, "")
);

// Corps en texte brut (lisible partout). On construit lignes = "Titre | T
  - Cont_Table_5 <GroupContainer@1.5.0> 
    - G_extincteurs <Gallery@2.15.0> Items==Filter('Helora - Extincteurs',StartsWith(BU.Value,varSite&"/"&varBloc&"/"&varEtage))
      - Image12 <Image@2.2.3> Image==ThisItem.Capture | OnSelect==Select(Parent)
      - Title11 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'BU: Pôle'.Value &"-"& ThisItem.'BU: Site'.Value & "-" & ThisItem.'BU: Bloc'.Value & "-" & ThisItem.'BU: Etage'.Value &"-" & ThisItem.Titre
      - Subtitle8 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Dernier contrôle: " & ThisItem.'Date dernier contrôle'
      - Body4 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Date de péremption: " & ThisItem.'Date de péremption'
      - NextArrow8 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==Select(Parent) | Tooltip=="Afficher les détails de l'élément"
      - Separator11 <Rectangle@2.3.0> OnSelect==Select(Parent)
      - Rectangle12 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
      - Body4_1 <Label@2.5.1> OnSelect==Select(Parent) | Text==DateDiff(Now(),ThisItem.'Date de péremption',"Days") & " jours restant avant péremption"
      - Icon10 <Classic/Icon@2.5.0> OnSelect==Select(Parent)
      - Subtitle8_1 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Dernière modification le :" & ThisItem.Modifié
      - Subtitle8_2 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Dernière modification par: " & ThisItem.'Modifié par'.DisplayName
      - Body4_2 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Statut.Value
    - Container6_2 <GroupContainer@1.5.0> 
  - BottomContainer1_3 <GroupContainer@1.5.0> 
    - Con_MyPdf_1 <GroupContainer@1.5.0> 
      - Gallery2_1 <Gallery@2.15.0> Items==
Filter('HEL-Element',StartsWith('Numéro du local GMAO',G_extincteurs.Selected.Titre)) | Visible==ViewPdf
        - Image3_1 <Image@2.2.3> Image==ThisItem.Photo | OnSelect==Select(Parent)
        - Title4_1 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'Type Element'
        - Subtitle1_1 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.GMAO
        - NextArrow2_1 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==Launch(ThisItem.'Lien vers l’élément')
//Select(Parent) | Tooltip=="Afficher les détails de l'élément"
        - Separator4_1 <Rectangle@2.3.0> OnSelect==Select(Parent)
        - Rectangle4_1 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
        - Subtitle1_18 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Garantie du " & First(Split(Text(ThisItem.'Garantie: Date de début'.Value), "T")).Value &" au " &First(Split(Text(ThisItem.'Garantie: Date de fin'.Value), "T")).Value
        - Subtitle1_20 <Label@2.5.1> OnSelect==Select(Parent) | Text==Text(ThisItem.'Garantie: Firme'.Value)
        - Subtitle1_22 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'Garantie: Référence'.Value
        - Subtitle1_19 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Entretien du " & First(Split(Text(ThisItem.'C_Entretien:Début'.Value), "T")).Value &" au " &First(Split(Text(ThisItem.'C_Entretien:Fin'.Value), "T")).Value
        - Subtitle1_21 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'C_Entretien:Firme'.Value
        - Subtitle1_23 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Contrat n°: "&ThisItem.'C_Entretien:numero contrat'.Value
        - Subtitle1_17 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Projet.Value & " | "& ThisItem.'Projet: Description'.Value
        - Subtitle1_24 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Réceptionné le "&First(Split(Text(ThisItem.'Projet: Fin'.Value), "T")).Value
        - Subtitle1_14 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Project"
        - Subtitle1_16 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Garantie:"
        - Subtitle1_15 <Label@2.5.1> OnSelect==Select(Parent) | Text=="Entretien:"
      - TextCanvas12 <Text@0.0.51> Text=="Résumé " &varSite & " bloc " & varBloc & If(!IsBlank(varEtage)," étage " & varEtage,"")
      - galleryExtincteursParStatut <Gallery@2.15.0> Items==AddColumns(
    GroupBy(
        AddColumns(Filter('Helora - Extincteurs',StartsWith(BU.Value,varSite&"/"&varBloc&"/"&varEtage)), StatutTexte, Coalesce(Statut.Value, "Sans statut")),
        StatutTexte, Rows
    ),
    Nb, CountRows(Rows)
)
        - Title12 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.StatutTexte
        - Subtitle9 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Nb
        - NextArrow10 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==Select(Parent) | Tooltip=="Afficher les détails de l'élément"
        - Separator12 <Rectangle@2.3.0> OnSelect==Select(Parent)
        - Rectangle14 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
    - Cont_Form_3 <GroupContainer@1.5.0> Visible==If(ViewPdf,false,true)
      - F_Room_3 <Form@2.4.4> DataSource=='Helora - Extincteurs' | DefaultMode==If(var_Edit,FormMode.Edit,FormMode.View) | Item==G_extincteurs.Selected
        - Titre_DataCard3 <TypedDataCard@1.0.8> Default==ThisItem.Titre | Update==DataCardValue11.Value
          - DataCardKey11 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue11 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage9 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible9 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - BU_DataCard2 <TypedDataCard@1.0.8> Default==ThisItem.BU | Update==DataCardValue12.Selected
          - DataCardKey12 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue12 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'Helora - Extincteurs'].BU)
          - ErrorMessage10 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible10 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Local_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Local | Update==Value(DataCardValue13.Value)
          - DataCardKey13 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue13 <NumberInput@2.9.12> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
          - ErrorMessage11 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible11 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Type d'extincteur_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Type d''extincteur' | Update==DataCardValue14.Selected
          - DataCardKey14 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue14 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'Helora - Extincteurs'].'Type d''extincteur')
          - ErrorMessage12 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible12 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Statut_DataCard2 <TypedDataCard@1.0.8> Default==ThisItem.Statut | Update==DataCardValue15.Selected
          - DataCardKey15 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue15 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'Helora - Extincteurs'].Statut)
          - ErrorMessage13 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible13 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Date installation_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Date installation' | Update==DataCardValue22.SelectedDate
          - DataCardKey22 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue22 <DatePicker@0.0.46> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode
          - ErrorMessage20 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible20 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Date de péremption_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Date de péremption' | Update==DataCardValue38.SelectedDate
          - DataCardKey38 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue38 <DatePicker@0.0.46> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode
          - ErrorMessage45 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible45 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Date dernier contrôle_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Date dernier contrôle' | Update==DataCardValue43.SelectedDate
          - DataCardKey43 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue43 <DatePicker@0.0.46> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode
          - ErrorMessage46 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible46 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Firme_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Firme | Update==DataCardValue47.Selected
          - DataCardKey47 <Text@0.0.51> Text==Parent.DisplayName
          - DataCardValue47 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'Helora - Extincteurs'].Firme)
          - ErrorMessage47 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
          - StarVisible47 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
        - Capture_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Capture | Update==Image13.Image
          - DataCardKey52 <Text@0.0.51> Text==Parent.DisplayName
          - Image13 <Image@2.2.3> DisplayMode==Parent.DisplayMode | Image==If(IsBlank(AddPicture1.Media), Parent.Default, AddPicture1.Media) | Tooltip==Parent.DisplayName
          - AddPicture1 <AddMedia@2.2.1> 
          - ErrorMessage48 <Text@0.0.51> Text==Parent.Error | Visible==Parent.DisplayMode=DisplayMode.Edit
          - StarVisible48 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
- Ic_Edit_3 <Classic/Icon@2.5.0> OnSelect==Set(var_Edit,true) | Visible==If(ViewPdf=true,false,!var_Edit)
- Ic_Cancel_4 <Classic/Icon@2.5.0> OnSelect==Set(var_Edit,false) | Visible==If(ViewPdf=true,false,var_Edit)
- Icon5_8 <Classic/Icon@2.5.0> OnSelect==SubmitForm(F_Room_3);Set(var_Edit,false) | Visible==If(ViewPdf=true,false,var_Edit)

## Scr_SIPP_Main  (32 contrôles)
- ScreenContainer3_6 <GroupContainer@1.5.0> 
  - HeaderContainer4_9 <GroupContainer@1.5.0> 
    - Image7_8 <Image@2.2.3> Image=='HELORA_logo+baseline_neg' | OnSelect==Navigate(Scr_Select)
    - TextCanvas6_16 <Text@0.0.51> Text==
    - TextCanvas6_17 <Text@0.0.51> Text=="Nora"
    - Image6_13 <Image@2.2.3> Image==HELORA_logo_sigle_neg
    - Icon9_10 <Classic/Icon@2.5.0> OnSelect==Set(ViewPdf,false);Set(My_Site,"");Set(My_Bloc,"");Set(My_Pole,"");Navigate(Scr_Intendance,ScreenTransition.UnCoverRight)
  - MainContainer3_6 <GroupContainer@1.5.0> 
    - Container51_2 <GroupContainer@1.5.0> 
      - ImageContainer51_4 <GroupContainer@1.5.0> 
        - Image51_6 <Image@2.2.3> Image=='detecteur-de-fumee'
      - TitleContainer51_4 <GroupContainer@1.5.0> 
        - FeatureItemButton51_3 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect== | Text=="Centraux incendie"
        - DescriptionText51_4 <Text@0.0.51> Text=="Listing centraux - messages gardes"
    - Container22_2 <GroupContainer@1.5.0> 
      - ImageContainer21_4 <GroupContainer@1.5.0> 
        - Image51_5 <Image@2.2.3> Image=='lance incendie' | OnSelect==Navigate(Scr_BioTech_Choix,ScreenTransition.CoverRight)
      - TitleContainer21_4 <GroupContainer@1.5.0> 
        - FeatureItemButton21_4 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate(Scr_ISE,ScreenTransition.Cover) | Text=="Hydrants"
        - DescriptionText21_4 <Text@0.0.51> Text=="Gestion"
    - Container41_4 <GroupContainer@1.5.0> 
      - ImageContainer41_6 <GroupContainer@1.5.0> 
        - Image41_6 <Image@2.2.3> Image=='extincteur-dincendie'
      - TitleContainer41_6 <GroupContainer@1.5.0> 
        - FeatureItemButton41_6 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate(Scr_SIPP_Extincteur,ScreenTransition.CoverRight) | Text=="Extincteurs"
        - DescriptionText41_6 <Text@0.0.51> Text=="Listing-Etats-Entretien"
    - Container7_3 <GroupContainer@1.5.0> 
      - ImageContainer1_7 <GroupContainer@1.5.0> 
        - Image2_7 <Image@2.2.3> Image==evac | OnSelect==Navigate('Scr_Entretien choix',ScreenTransition.CoverRight)
      - TitleContainer1_7 <GroupContainer@1.5.0> 
        - FeatureItemButton1_7 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==
Navigate(Scr_Prisme, ScreenTransition.CoverRight,{ varMode : false, mode:"Vues" }) | Text=="Plans d'évacuation"
        - DescriptionText1_7 <Text@0.0.51> Text=="Rack à plan"

## Scr_Select  (37 contrôles)
- ScreenContainer3 <GroupContainer@1.5.0> 
  - HeaderContainer4_1 <GroupContainer@1.5.0> 
    - Image7 <Image@2.2.3> Image=='HELORA_logo+baseline_neg'
    - TextCanvas6_1 <Text@0.0.51> Text==
    - TextCanvas6 <Text@0.0.51> Text=="Nora"
    - Image6 <Image@2.2.3> Image==HELORA_logo_sigle_neg
  - MainContainer3 <GroupContainer@1.5.0> 
    - Container7 <GroupContainer@1.5.0> 
      - ImageContainer1 <GroupContainer@1.5.0> 
        - Image2 <Image@2.2.3> Image=="data:image/svg… (973 chars)"
      - TitleContainer1 <GroupContainer@1.5.0> 
        - FeatureItemButton1 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | Text=="Business Intelligence Mastering"
        - DescriptionText1 <Text@0.0.51> Text=="Executive & TOP Management"
    - Container22 <GroupContainer@1.5.0> 
      - ImageContainer21 <GroupContainer@1.5.0> 
        - Image21 <Image@2.2.3> Image==HELORA_icons_hopital
      - TitleContainer21 <GroupContainer@1.5.0> 
        - FeatureItemButton21 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate(Scr_ISE,ScreenTransition.Cover) | Text=="Building Inventory Management"
        - DescriptionText21 <Text@0.0.51> Text=="Site & element's Exploitation"
    - Container31 <GroupContainer@1.5.0> 
      - ImageContainer31 <GroupContainer@1.5.0> 
        - Image31 <Image@2.2.3> Image==HELORA_icons_invest
      - TitleContainer31 <GroupContainer@1.5.0> 
        - FeatureItemButton31 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | Text=="Billing & Invoices Monitoring"
        - DescriptionText31 <Text@0.0.51> Text=="Projects infrastructure & Cellule Travaux"
    - Container41 <GroupContainer@1.5.0> 
      - ImageContainer41 <GroupContainer@1.5.0> 
        - Image41 <Image@2.2.3> Image==HELORA_icons_Intendance | OnSelect==Navigate(Scr_Intendance,ScreenTransition.CoverRight)
      - TitleContainer41 <GroupContainer@1.5.0> 
        - FeatureItemButton41 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate(Scr_Intendance,ScreenTransition.CoverRight) | Text=="Building Intendance Management"
        - DescriptionText41 <Text@0.0.51> Text=="Prévention - Maintenance - Biotech - Entretien - Environnement"
    - Container51 <GroupContainer@1.5.0> 
      - ImageContainer51 <GroupContainer@1.5.0> 
        - Image51 <Image@2.2.3> Image==HELORA_icons_BIM
      - TitleContainer51 <GroupContainer@1.5.0> 
        - FeatureItemButton51 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate(Scr_Select_Building_info_modeling,ScreenTransition.CoverRight) | Text=="Building Information Modeling"
        - DescriptionText51 <Text@0.0.51> Text==

## Scr_Select_Building_info_modeling  (38 contrôles)
- ScreenContainer3_4 <GroupContainer@1.5.0> 
  - HeaderContainer4_7 <GroupContainer@1.5.0> 
    - Image7_6 <Image@2.2.3> Image=='HELORA_logo+baseline_neg'
    - TextCanvas6_12 <Text@0.0.51> Text==
    - TextCanvas6_13 <Text@0.0.51> Text=="Nora"
    - Image6_11 <Image@2.2.3> Image==HELORA_logo_sigle_neg
    - Icon9_7 <Classic/Icon@2.5.0> OnSelect==Set(ViewPdf,false);Set(My_Site,"");Set(My_Bloc,"");Set(My_Pole,"");Navigate(Scr_Select,ScreenTransition.UnCoverRight)
  - MainContainer3_4 <GroupContainer@1.5.0> 
    - RIU <GroupContainer@1.5.0> 
      - ImageContainer51_2 <GroupContainer@1.5.0> 
        - Image51_3 <Image@2.2.3> Image==HELORA_icons_hopital
      - TitleContainer51_2 <GroupContainer@1.5.0> 
        - FeatureItemButton51_2 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate(Scr_Import,ScreenTransition.CoverRight) | Text=="Room Information Update"
        - DescriptionText51_2 <Text@0.0.51> Text=="🗂️ + ✏️ Update Helo-ISE"
    - EMS <GroupContainer@1.5.0> 
      - ImageContainer21_2 <GroupContainer@1.5.0> 
        - Image21_1 <Image@2.2.3> Image=="data:image/svg… (853 chars)"
      - TitleContainer21_2 <GroupContainer@1.5.0> 
        - FeatureItemButton21_2 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Launch("https://helorabe.sharepoint.com/sites/masterplan/Lists/HELElement/AllItems.aspx") | Text=="Element Managing System"
        - DescriptionText21_2 <Text@0.0.51> Text=="🏢 + ⚙️ Site & element's Exploitation"
    - ETMS <GroupContainer@1.5.0> 
      - ImageContainer41_4 <GroupContainer@1.5.0> 
        - Image41_4 <Image@2.2.3> Image=="data:image/svg… (1901 chars)" | OnSelect==Navigate(Scr_Intendance,ScreenTransition.CoverRight)
      - TitleContainer41_4 <GroupContainer@1.5.0> 
        - FeatureItemButton41_4 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Launch("https://helorabe.sharepoint.com/sites/masterplan/Lists/HELElementType/AllItems.aspx") | Text=="Element Type Managing System"
        - DescriptionText41_4 <Text@0.0.51> Text=="🏢 + 🌱🧪🔧 "
    - Container7_4 <GroupContainer@1.5.0> 
      - ImageContainer1_4 <GroupContainer@1.5.0> 
        - Image2_4 <Image@2.2.3> Image=="data:image/svg… (2125 chars)"
      - TitleContainer1_4 <GroupContainer@1.5.0> 
        - FeatureItemButton1_4 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Navigate(Scr_Select_File_Type_management,ScreenTransition.CoverRight) | Text=="File Type Management Système"
        - DescriptionText1_4 <Text@0.0.51> Text=="📁📝 Admnistration - Gestion Documentaire"
    - FMS <GroupContainer@1.5.0> 
      - ImageContainer1_3 <GroupContainer@1.5.0> 
        - Image2_3 <Image@2.2.3> Image=="data:image/svg… (382 chars)"
      - TitleContainer1_3 <GroupContainer@1.5.0> 
        - FeatureItemButton1_3 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==
Navigate(Scr_Prisme, ScreenTransition.CoverRight,{ varMode : true }) | Text=="File Management Système : PRISME"
        - DescriptionText1_3 <Text@0.0.51> Text=="📤 Plateforme de référence pour l'information structurée,
la modélisation et les Echanges"

## Scr_Select_File_Type_management  (38 contrôles)
- ScreenContainer3_5 <GroupContainer@1.5.0> 
  - HeaderContainer4_8 <GroupContainer@1.5.0> 
    - Image7_7 <Image@2.2.3> Image=='HELORA_logo+baseline_neg'
    - TextCanvas6_14 <Text@0.0.51> Text==
    - TextCanvas6_15 <Text@0.0.51> Text=="Nora"
    - Image6_12 <Image@2.2.3> Image==HELORA_logo_sigle_neg
    - Icon9_8 <Classic/Icon@2.5.0> OnSelect==Set(ViewPdf,false);Set(My_Site,"");Set(My_Bloc,"");Set(My_Pole,"");Navigate(Scr_Select_Building_info_modeling,ScreenTransition.UnCoverRight)
  - MainContainer3_5 <GroupContainer@1.5.0> 
    - RIU_1 <GroupContainer@1.5.0> 
      - ImageContainer51_3 <GroupContainer@1.5.0> 
        - Image51_4 <Image@2.2.3> Image=="data:image/svg… (678 chars)"
      - TitleContainer51_3 <GroupContainer@1.5.0> 
        - Type de documents <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Launch("https://helorabe.sharepoint.com/sites/masterplan/Lists/Helora%20%20Types%20de%20documents/AllItems.aspx") | Text=="Doc’s Type Management"
        - DescriptionText51_3 <Text@0.0.51> Text=="🗂️ Gérer les types de documents"
    - EMS_1 <GroupContainer@1.5.0> 
      - ImageContainer21_3 <GroupContainer@1.5.0> 
        - Image21_2 <Image@2.2.3> Image=="data:image/svg… (682 chars)"
      - TitleContainer21_3 <GroupContainer@1.5.0> 
        - FeatureItemButton21_3 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Launch("https://helorabe.sharepoint.com/sites/masterplan/Lists/Helora%20%20Phases/AllItems.aspx") | Text=="Phase’s Docs Type Management"
        - DescriptionText21_3 <Text@0.0.51> Text=="📆 Organiser les phases documentaires"
    - ETMS_1 <GroupContainer@1.5.0> 
      - ImageContainer41_5 <GroupContainer@1.5.0> 
        - Image41_5 <Image@2.2.3> Image=="data:image/svg… (1235 chars)" | OnSelect==Navigate(Scr_Intendance,ScreenTransition.CoverRight)
      - TitleContainer41_5 <GroupContainer@1.5.0> 
        - FeatureItemButton41_5 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Launch("https://helorabe.sharepoint.com/sites/masterplan/Lists/Helora%20%20Disciplines%20et%20Techniques/AllItems.aspx") | Text=="Object’s Doc’s Type Management"
        - DescriptionText41_5 <Text@0.0.51> Text=="🧱 Définir disciplines & techniques"
    - FMS_1 <GroupContainer@1.5.0> 
      - ImageContainer1_5 <GroupContainer@1.5.0> 
        - Image2_5 <Image@2.2.3> Image=="data:image/svg… (382 chars)"
      - TitleContainer1_5 <GroupContainer@1.5.0> 
        - FeatureItemButton1_5 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect==Launch("https://helorabe.sharepoint.com/sites/masterplan/Olivia/Forms/AllItems.aspx?id=%2Fsites%2Fmasterplan%2FOlivia%2FPRISME") | Text=="PRISME"
        - DescriptionText1_5 <Text@0.0.51> Text=="📤 Plateforme de référence pour l'information structurée,
la modélisation et les Echanges"
    - Container7_5 <GroupContainer@1.5.0> 
      - ImageContainer1_6 <GroupContainer@1.5.0> 
        - Image2_6 <Image@2.2.3> Image=="data:image/svg… (430 chars)"
      - TitleContainer1_6 <GroupContainer@1.5.0> 
        - FeatureItemButton1_6 <Button@0.0.45> AccessibleLabel=="Bouton Élément proposé" | OnSelect== | Text=="Documentary Base Export"
        - DescriptionText1_6 <Text@0.0.51> Text=="🧾 Exporter une nomenclature"

## Scr_modification  (48 contrôles)
  [screen] OnVisible: =EditMode=false;Clear(data2edit);Reset(G_2edit)
- Cont_Choix <GroupContainer@1.5.0> 
  - G_Bloc_2 <Gallery@2.15.0> Items==Distinct(Filter(alldata,Site=MonSite),Bloc)
    - T_Bloc_3 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Value
    - NextArrow3_3 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==Select(Parent) | Tooltip=="Afficher les détails de l'élément"
    - Separator3_3 <Rectangle@2.3.0> OnSelect==Select(Parent)
    - Rectangle3_3 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
  - G_Local <Gallery@2.15.0> Items==Filter(alldata,Site=MonSite,Bloc=G_Bloc_2.Selected.Value,Etage=G_Etage.Selected.Value) | OnSelect==If(CountRows(Filter(G_2edit.AllItems,Body1.Text=ThisItem.Titre))=0,Collect(data2edit,ThisItem),"nothing")

//If(IsBlank(Filter(G_2edit.AllItems; Body1.Text = ThisItem.Titre));Collect(data2edit;ThisItem);"nothing")
    - Image1 <Image@2.2.3> Image==ThisItem.QR_Code | OnSelect==Select(Parent)
    - Title1 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Titre
    - NextArrow1 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==Select(Parent) | Tooltip=="Afficher les détails de l'élément"
    - Separator1 <Rectangle@2.3.0> OnSelect==Select(Parent)
    - Rectangle1 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
    - Title1_1 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'Nom local'
    - Title1_2 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Service
  - G_Etage <Gallery@2.15.0> Items==//Distinct(Filter(CHJ;Bloc=G_Bloc_2.Selected.Value);Etage)
Distinct(Filter(alldata,Site=MonSite,Bloc=G_Bloc_2.Selected.Value),Etage)
    - T_Bloc_4 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Value
    - NextArrow3_4 <Classic/Icon@2.5.0> AccessibleLabel==Self.Tooltip | OnSelect==Select(Parent) | Tooltip=="Afficher les détails de l'élément"
    - Separator3_4 <Rectangle@2.3.0> OnSelect==Select(Parent)
    - Rectangle3_4 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
- Cont_Titre_1 <GroupContainer@1.5.0> 
  - Label2_3 <Label@2.5.1> Text=="NoraH"
  - Image1_5 <Image@2.2.3> Image==Helora
  - Icon1 <Classic/Icon@2.5.0> OnSelect==Clear(data2edit);Navigate(Scr_Home,ScreenTransition.UnCoverRight)
- Container2 <GroupContainer@1.5.0> 
  - G_2edit <Gallery@2.15.0> Items==Sort(data2edit,Titre,SortOrder.Ascending)
    - Title2 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.'Nom local'
    - Subtitle3 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Service
    - Body1 <Label@2.5.1> OnSelect==Select(Parent) | Text==ThisItem.Titre
    - Separator2 <Rectangle@2.3.0> OnSelect==Select(Parent)
    - Rectangle5 <Rectangle@2.3.0> OnSelect==Select(Parent) | Visible==ThisItem.IsSelected
    - Icon3 <Classic/Icon@2.5.0> OnSelect==Remove(data2edit,ThisItem)
    - Icon4 <Classic/Icon@2.5.0> OnSelect==Select(Parent) | Visible==Not(Ic_Loc_ok.Visible)
    - CB_Local <Classic/ComboBox@2.4.0> Items==
    Distinct(Filter(alldata,Site=MonSite,Bloc=G_Bloc_2.Selected.Value,Etage=G_Etage.Selected.Value),'Nom local') | OnChange== | OnSelect==Select(Parent)
    - Toogle_Existe <Classic/Toggle@2.1.0> Default==true | OnSelect==Select(Parent)
    - CB_Service <Classic/ComboBox@2.4.0> Items==Distinct(alldata,Service) | OnSelect==Select(Parent)
    - Ic_Loc_ok <Classic/Icon@2.5.0> OnSelect==Reset(CB_Local) | Visible==If((Len(CB_Local.SearchText)>=18||Len(CB_Local.Selected.Value)>=18),true,false)
    - Ic_SerV_ok <Classic/Icon@2.5.0> OnSelect==Reset(CB_Service) | Visible==If((Len(CB_Service.SearchText)>=18||Len(CB_Service.Selected.Value)>=18),true,false)
    - Icon4_1 <Classic/Icon@2.5.0> OnSelect==Select(Parent) | Visible==Not(Ic_SerV_ok.Visible)
  - Rectangle2 <Rectangle@2.3.0> 
  - Icon2_1 <Classic/Icon@2.5.0> OnSelect==UpdateContext({EditMode : false});Clear(data2edit) | Visible==EditMode
  - Icon6 <Classic/Icon@2.5.0> OnSelect==Clear(matable);
ForAll(
    G_2edit.AllItems,
    Collect(
        matable,
        {
            Nr: ThisRecord.Nom,
            Nom_Obsolète: ThisRecord.'Nom local',
            Service_Obsolète: ThisRecord.Service,
            Nouveau_Nom: If(
            
- Container4 <GroupContainer@1.5.0> 
  - Label3 <Label@2.5.1> Text=="User :"
  - L_UserMail <Label@2.5.1> Text=='Utilisateursd’Office365'.MyProfile().Mail
  - L_Date <Label@2.5.1> Text==DateValue(Now())
  - Label3_2 <Label@2.5.1> Text=="Raison : "
  - DropD_Raison <Classic/DropDown@2.3.1> Items==//Distinct(Filter('Liste des projets'; And(Site.Value = MonSite; Statut.Value ="Exécution"));Description)
Distinct(Sort(Filter('Liste des projets',And(Or(Site.Value=MonSite,Site.Value="HEL"),Statut.Value="Exécution")),Nom,SortOrder.Ascending),Description)
//[
  - T_NumRaison <Classic/TextInput@2.3.2> Default=="BIM-"&LookUp('Liste des projets',Description=DropD_Raison.SelectedText.Value,Project_ID)

## Screen1  (74 contrôles)
- ScreenContainer1 <GroupContainer@1.5.0> 
  - HeaderContainer1 <GroupContainer@1.5.0> 
    - Header1 <Header@0.0.44> 
  - MainContainer1 <GroupContainer@1.5.0> 
    - Form1 <Form@2.4.4> DataSource=='Liste des sites' | Item==First('Liste des sites')
      - Title_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Title | Update==DataCardValue24.Value
        - DataCardKey24 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue24 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
        - ErrorMessage23 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible23 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Lieu_dit_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Lieu_dit | Update==DataCardValue25.Value
        - DataCardKey25 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue25 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
        - ErrorMessage24 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible24 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Pôle_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Pôle | Update==DataCardValue29.Selected
        - DataCardKey29 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue29 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'Liste des sites'].Pôle)
        - ErrorMessage28 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible28 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Statut_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Statut | Update==DataCardValue30.Selected
        - DataCardKey30 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue30 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'Liste des sites'].Statut)
        - ErrorMessage29 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible29 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - ville_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.ville | Update==DataCardValue31.Value
        - DataCardKey31 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue31 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
        - ErrorMessage30 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible30 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - pays_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.pays | Update==DataCardValue32.Value
        - DataCardKey32 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue32 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
        - ErrorMessage31 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible31 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - CP_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.CP | Update==DataCardValue33.Value
        - DataCardKey33 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue33 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
        - ErrorMessage32 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible32 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Code Site_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Code Site' | Update==DataCardValue34.Value
        - DataCardKey34 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue34 <TextInput@0.0.54> AccessibleLabel==Parent.DisplayName | DisplayMode==Parent.DisplayMode | Value==Parent.Default
        - ErrorMessage33 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible33 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Pôle: Description_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Pôle: Description'
        - DataCardKey35 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue35 <ComboBox@0.0.51> DefaultSelectedItems==[Parent.Default] | DisplayMode==DisplayMode.View | Items==Choices([@'Liste des sites'].'Pôle: Description')
      - Catégorie_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.Catégorie | Update==DataCardValue36.Selected
        - DataCardKey36 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue36 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'Liste des sites'].Catégorie)
        - ErrorMessage34 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible34 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Responsable Sécurité_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Responsable Sécurité' | Update==DataCardValue28.Selected
        - DataCardKey28 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue28 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'Liste des sites'].'Responsable Sécurité')
        - ErrorMessage27 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible27 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Responsable Maintenance_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Responsable Maintenance' | Update==DataCardValue27.Selected
        - DataCardKey27 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue27 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'Liste des sites'].'Responsable Maintenance')
        - ErrorMessage26 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible26 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Responsable BIM_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Responsable BIM' | Update==DataCardValue37.SelectedItems
        - DataCardKey37 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue37 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'Liste des sites'].'Responsable BIM')
        - ErrorMessage35 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible35 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
      - Responsable Prévention_DataCard1 <TypedDataCard@1.0.8> Default==ThisItem.'Responsable Prévention' | Update==DataCardValue26.Selected
        - DataCardKey26 <Text@0.0.51> Text==Parent.DisplayName
        - DataCardValue26 <ComboBox@0.0.51> AccessibleLabel==Parent.DisplayName | DefaultSelectedItems==[Parent.Default] | DisplayMode==Parent.DisplayMode | Items==Choices([@'Liste des sites'].'Responsable Prévention')
        - ErrorMessage25 <Text@0.0.51> Text==Parent.Error | Visible==And(!IsBlank(Parent.Error), Parent.DisplayMode=DisplayMode.Edit)
        - StarVisible25 <Text@0.0.51> Text=="*" | Visible==And(Parent.Required, Parent.DisplayMode=DisplayMode.Edit)
  - FooterContainer1 <GroupContainer@1.5.0> 

## Screen2  (5 contrôles)
- Gallery8 <Gallery@2.15.0> Items=='Helora - Document Management System'
  - TextCanvas10 <Text@0.0.51> Text==ThisItem.Titre
  - Gallery10 <Gallery@2.15.0> Items==Filter('Helora - Documents Indice Management',Document.Value = TextCanvas10.Text) | Visible==Test
    - TextCanvas15 <Text@0.0.51> Text==ThisItem.Titre
  - ButtonCanvas5 <Button@0.0.45> OnSelect==UpdateContext({Test:!Test})