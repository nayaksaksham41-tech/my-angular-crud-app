import { Component } from '@angular/core';
import { ItemListComponent } from './components/item-list/item-list.component';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [ItemListComponent],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {
}
