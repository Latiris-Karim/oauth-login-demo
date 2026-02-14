import { Routes } from '@angular/router';
import { LoginComponent } from './app/login/login';
import { QuotesComponent } from './app/quotes/quotes';
export const routes: Routes = [
  { path: '', component: LoginComponent },
  { path: 'quotes', component: QuotesComponent}
];
